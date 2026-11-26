# AI Engineering Learning

LLM 原理、推理、Agent、RAG、Memory、模型训练及部署，优先学习底层原理和工程实践。


## 1. LLM Fundamentals

- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/)
- [3Blue1Brown - Neural Networks](https://www.3blue1brown.com/topics/neural-networks)
- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)

学习内容：
- Tokenization / Embedding
- Transformer / Attention
- Decoder-only Architecture
- Next Token Prediction
- Context Window
- Temperature / Top-K / Top-P

## 2. Inference & Deployment

- [Hugging Face Transformers](https://huggingface.co/docs/transformers)
- [vLLM](https://docs.vllm.ai/)
- [SGLang](https://docs.sglang.ai/)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)

学习内容：
- Prefill / Decode
- KV Cache
- Attention
- Quantization（INT8 / INT4）
- GPU Memory
- Continuous Batching
- PagedAttention
- Speculative Decoding
- TTFT / TPOT
- 模型部署、推理性能与吞吐量

## 3. AI Application & Agent Engineering

### 基础

- LLM API
- Prompt Engineering
- Context Engineering
- Structured Output
- Tool Calling / Function Calling
- Agent Loop
- State / Context Management
- Planning / Reflection
- Workflow
- Error Handling / Retry
- Human-in-the-Loop

### Agent Frameworks

| Framework | 关注点 |
|---|---|
| [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) | State、Graph、Checkpoint、Workflow |
| [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) | Agent、Workflow、Middleware、.NET 集成 |
| [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) | Tool、Handoff、Agent 协作 |
| [LangChain](https://python.langchain.com/docs/) | 模型、工具、检索生态 |
| [CrewAI](https://docs.crewai.com/) | Role-based Multi-Agent |

优先学习 Agent 原理，框架选择性学习，不追求全覆盖。

## 4. MCP & Agent Ecosystem

- [MCP Official Docs](https://modelcontextprotocol.io/)
- [Hugging Face MCP Course](https://huggingface.co/learn/mcp-course/en/unit0/introduction)

关注：
- MCP Client / Server
- Tools / Resources / Prompts
- Tool Discovery
- Agent Skills
- A2A
- Agent Interoperability

## 5. RAG & Retrieval

- [RAGFlow](https://github.com/infiniflow/ragflow)
- [SAG-Wiki](https://github.com/Zleap-AI/SAG-Wiki)

学习内容：
- Embedding / Vector Search
- BM25
- Chunking
- Hybrid Search
- Rerank
- RRF
- Query Rewrite
- HyDE
- Metadata Filtering
- Multi-hop Retrieval
- Iterative Retrieval
- Evidence-based Retrieval

实践方向：
- 对比 BM25 与 Vector Search
- 实现 Hybrid Retrieval
- Rerank 优化
- 研究 SAG / SAG2
- RAG Evaluation（Recall@K、MRR、NDCG）

## 6. Agent Memory

- [Hello-Agents](https://hello-agents.datawhale.cc/)
- [Mem0](https://github.com/mem0ai/mem0)
- [LangGraph Memory](https://docs.langchain.com/oss/python/langgraph/add-memory)

学习内容：
- Short-term / Long-term Memory
- Episodic / Semantic / Procedural Memory
- Memory Extraction
- Memory Write / Retrieval / Update
- Consolidation
- Forgetting / Decay
- Memory Conflict Resolution
- Agentic Memory

Research：
- MemT-1.0
- REMORY
- Neural Memory
- Memory-native Models

## 7. Evaluation & Reliability

- [Ragas](https://github.com/vibrantlabsai/ragas)
- [DeepEval](https://github.com/confident-ai/deepeval)
- [OpenTelemetry](https://opentelemetry.io/)

学习内容：
- LLM / RAG / Agent Evaluation
- Benchmark / Golden Dataset
- LLM-as-a-Judge
- Task Success Rate
- Retrieval Metrics
- Tracing / Observability
- Hallucination
- Prompt Injection
- Tool Security
- Reliability / Retry / Timeout
- Cost / Latency

## 8. Model Training & Fine-tuning

- [PyTorch Tutorials](https://pytorch.org/tutorials/)
- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/)
- [nanoGPT](https://github.com/karpathy/nanoGPT)
- [PEFT](https://github.com/huggingface/peft)

学习内容：
- Neural Network / Tensor / Autograd
- Loss / Gradient / Optimizer
- Training Loop
- Dataset / Data Cleaning
- Pretraining
- SFT / Instruction Tuning
- LoRA / QLoRA
- DPO / RLHF / GRPO

## 9. AI Infrastructure

- [CUDA](https://docs.nvidia.com/cuda/)
- [PyTorch](https://pytorch.org/docs/stable/)
- [vLLM](https://docs.vllm.ai/)
- [SGLang](https://docs.sglang.ai/)

学习内容：
- GPU Architecture / CUDA
- VRAM / Memory Bandwidth
- Compute-bound / Memory-bound
- Data / Tensor / Pipeline Parallelism
- Distributed Training
- Distributed Inference
- Model Serving
- Scheduling / Batching / Scaling
