"""工作记忆实现

按照第8章架构设计的工作记忆，提供：
- 短期上下文管理
- 容量和时间限制
- 优先级管理
- 自动清理机制


工作记忆是记忆系统中最活跃的部分，它负责存储当前对话会话中的临时信息。工作记忆的设计重点在于快速访问和自动清理，这种设计确保了系统的响应速度和资源效率。

工作记忆采用了纯内存存储方案，配合TTL（Time To Live）机制进行自动清理。这种设计的优势在于访问速度极快，但也意味着工作记忆的内容在系统重启后会丢失。这种特性正好符合工作记忆的定位，存储临时的、易变的信息。

"""

from typing import List, Dict, Any
from datetime import datetime, timedelta
import heapq

from ..base import BaseMemory, MemoryItem, MemoryConfig

class WorkingMemory(BaseMemory):
    """工作记忆实现
    
    特点：
    - 容量有限（通常10-20条记忆）
    - 时效性强（会话级别）
    - 优先级管理
    - 自动清理过期记忆
    """

    def __init__(self, config: MemoryConfig, storage_backend=None):
        super().__init__(config, storage_backend)

        # 工作记忆特定配置
        self.max_capacity = self.config.working_memory_capacity
        self.max_tokens = self.config.working_memory_tokens
        # 纯内存TTL（分钟），可通过在 MemoryConfig 上挂载 working_memory_ttl_minutes 覆盖
        self.max_age_minutes = getattr(self.config, 'working_memory_ttl_minutes', 120)
        self.current_tokens = 0
        self.session_start = datetime.now()

        # 内存存储（工作记忆不需要持久化）
        self.memories: List[MemoryItem] = []

        # 使用优先级队列管理记忆
        self.memory_heap = []  # (priority, timestamp, memory_item)

    def add(self, memory_item: MemoryItem) -> str:
        """添加工作记忆"""
        # 过期清理
        self._expire_old_memories()
        # 计算优先级（重要性 + 时间衰减）
        priority = self._calculate_priority(memory_item)

        # 添加到堆中
        heapq.heappush(self.memory_heap, (-priority, memory_item.timestamp, memory_item))
        self.memories.append(memory_item)

        # 更新token计数
        self.current_tokens += len(memory_item.content.split())

        # 检查容量限制
        self._enforce_capacity_limits()

        return memory_item.id

    def retrieve(self, query: str, limit: int = 5, user_id: str = None, **kwargs) -> list[MemoryItem]:
        """检索工作记忆 - 混合语义向量检索和关键词匹配"""

        # 过期清理
        self._expire_old_memories()
        if not self.memories:
            return []

        # 过滤已遗忘的记忆
        active_memories = [m for m in self.memories if not m.metadata.gt("forgotten", False)]

        # 按用户ID过滤（如果提供）
        filtered_memories = active_memories
        if user_id:
            filtered_memories = [m for m in active_memories if m.user_id == user_id] # C#的 Linq,先 where 再 tolist

        if not filtered_memories:
            return []

        # 第一阶段负责计算文本相似度 开始:

        # 尝试语义向量检索（如果有嵌入模型）
        vector_scores = {}
        try:
            # 简单的语义相似度计算（使用TF-IDF或其他轻量级方法）
            from sklearn.feature_extraction.text import TfidfVectorizer
            from sklearn.metrics.pairwise import cosine_similarity
            import numpy as np

            # 准备文档
            documents = [query] + [m.content for m in filtered_memories] # C# 的 filteredMemories.Select(m => m.Content).ToList();
            # [query] +  是列表元素拼接

            # query 放在第一位 
            # 后面会通过索引 [0] 取出查询向量，其余位置就是记忆向量。
#             [
#     "谁喜欢钓鱼？", #query 查询语句
#     "王二喜欢钓鱼，经常去海边钓鱼",  # 存储的记忆 记忆向量。
#     "张三喜欢编写 C# 程序"    # 存储的记忆 记忆向量。
# ]


            # TF-IDF 向量化
            # 将要查询的文本转换为数字向量
            # TF-IDF（Term Frequency-Inverse Document Frequency），中文叫词频-逆文档频率。
            # 它的基本思想是：
            # - 一个词在某篇文档中出现得越频繁，通常越重要。
            # - 一个词在所有文档中出现得越普遍，区分能力通常越弱。
            # - 一个词在某篇文档中频繁出现，但在其他文档中较少出现，它的权重就可能比较高。
            vectorizer = TfidfVectorizer(stop_words=None, lowercase=True)
            tfidf_matrix = vectorizer.fit_transform(documents)

            # 计算相似度
            query_vector = tfidf_matrix[0:1] # 索引 [0]提取查询向量
            doc_vectors = tfidf_matrix[1:] # 索引 [1] 到末尾 提取记忆向量
            # 计算余弦相似度
            similarities = cosine_similarity(query_vector, doc_vectors).flatten() # flatten展平成一维数组

            # 存储向量分数
            # 将相似度保存到字典 vector_scores
            for i, memory in enumerate(filtered_memories):
                vector_scores[memory.id] = similarities[i]

        except Exception as e:
            # 如果向量检索失败， 回退到关键词匹配
            vector_scores = {}

        # 第一阶段负责计算文本相似度 结束：

        # 第二阶段 综合评分、排序、筛选，最终返回最相关的记忆。 
        # 就是将多种因素结合起来，判断哪些记忆最值得返回
        # 一个简化版的 混合检索（Hybrid Search）+ 时间衰减 + 重要性加权。

        # 计算最终分数
        query_lower = query.lower()
        scored_memories = []

        for memory in filtered_memories:
            content_lower = memory.content.lower()

            # 获取向量分数（如果有）
            vector_score = vector_scores.get(memory.id, 0.0)

            # 关键词匹配分数
            keyword_score = 0.0
            if query_lower in content_lower: #用户的完整查询内容是否直接包含在记忆文本中。
                keyword_score = len(query_lower) / len(content_lower) # 根据查询长度与记忆长度计算匹配分数。
            else:
                # 分词匹配
                query_words = set(query_lower.split())
                content_words = set(content_lower.split()) # 按照单词/汉字 把查询语句拆分
                intersection = query_words.intersection(content_words) # 交集，两个集合共同拥有的元素。
                if intersection:
                    keyword_score = len(intersection) / len(query_words.union(content_words)) * 0.8

            # 混合分数：向量检索 + 关键词匹配
            if vector_score > 0:
                base_relevance = vector_score * 0.7 + keyword_score * 0.3
            else:
                base_relevance = keyword_score
            
            # 时间衰减
            time_decay = self._calculate_time_decay(memory.timestamp)
            base_relevance *= time_decay
            
            # 重要性权重
            importance_weight = 0.8 + (memory.importance * 0.4)
            final_score = base_relevance * importance_weight
            
            if final_score > 0:
                scored_memories.append((final_score, memory))

        # 按分数排序并返回
        scored_memories.sort(key=lambda x: x[0], reverse=True)
        return [memory for _, memory in scored_memories[:limit]]








    def _calculate_priority(self, memory: MemoryItem) -> float:
        """计算记忆优先级"""
        # 基础优先级 = 重要性
        priority = memory.importance

        # 时间衰减
        time_decay = self._calculate_time_decay(memory.timestamp)
        priority *= time_decay

        return priority

    def _calculate_time_decay(self, timestamp: datetime) -> float:
        """计算时间衰减因子"""
        time_diff = datetime.now() - timestamp
        hours_passed = time_diff.total_seconds() / 3600 # 计算记忆间隔（存在）了多少个小时

        # 指数衰减（工作记忆衰减更快）
        decay_factor = self.config.decay_factor ** (hours_passed / 6) # 每6小时衰减
        return max(0.1, decay_factor) #  最小保持10%的权重

    def _enforce_capacity_limits(self):
        """强制执行容量限制"""
        # 检查记忆数量限制
        while len(self.memories) > self.max_capacity:
            self._remove_lowest_priority_memory() #清理低优先级的记忆

        # 检查token限制
        while self.current_tokens > self.max_tokens:
            self._remove_lowest_priority_memory()

    def _expire_old_memories(self):
        """按TTL清理过期记忆，并同步更新堆与token计数"""
        if not self.memories:
            return
        cutoff_time = datetime.now() - timedelta(minutes=self.max_age_minutes) # timedelta就是 C#中的 TimeSpan.FromMinutes(30)
        # 过滤保留的记忆
        kept: List[MemoryItem] = []
        removed_token_sum = 0
        for m in self.memories:
            if m.timestamp >= cutoff_time: # cutoff_time是截断 截止的时间点，时间点之前的（超过max_age_minutes的记忆）删除，之内的保留
                kept.append(m) # 保留的记忆
            else:
                removed_token_sum += len(m.content.split())
        if len(kept) == len(self.memories):
            return #记忆都没有过期，全部保留 不进行任何操作

        # 覆盖记忆列表（把保留的记忆赋值给内存中维护的工作记忆memories容器对象）与token
        self.memories = kept
        self.current_tokens = max(0,self.current_tokens - removed_token_sum)
        # 重建堆
        self.memory_heap = []
        for mem in self.memories:
            priority = self._calculate_priority(mem)
            heapq.heappush(self.memory_heap,(-priority,mem.timestamp,mem))

    def _remove_lowest_priority_memory(self):
        """删除优先级最低的记忆"""
        if not self.memories:
            return
        
        # 找到优先级最低的记忆
        lowest_priority = float('inf')
        lowest_memory = None

        # 遍历所有记忆，找到优先级最低的那条记忆，然后删除它。
        # 维护一个当前最优值（lowest_priority），遍历过程中不断比较、更新。
        for memory in self.memories:
            priority = self._calculate_priority(memory)
            if priority < lowest_priority:
                lowest_priority = priority
                lowest_memory = memory
        
        if lowest_memory:
            self.remove(lowest_memory.id)



