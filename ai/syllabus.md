# AI learning syllabus

Learn enough to understand, build, test, and explain AI systems. Work through the stages in order; revisit foundations when a project exposes a gap.

> [!note] When to tick a topic
> Tick it when you can explain it in your own words and demonstrate it with a small example. Watching a video alone is not completion.

For each topic, keep a short explanation, an example or Excalidraw diagram, practice/code links, sources, and open questions. Create folders under `ai/` only as you need them; the suggested names below are optional.

---

## 1. Foundations

Suggested folder: `ai/foundations/`

- [ ] AI vs machine learning vs deep learning vs generative AI.
- [ ] Training vs inference; model parameters vs hyperparameters.
- [ ] Python essentials: functions, collections, classes, type hints, environments, and packages.
- [ ] Working with JSON, HTTP APIs, API keys, and environment variables.
- [ ] NumPy arrays and Pandas data manipulation.
- [ ] Practical maths: vectors, matrices, dot products, and cosine similarity.
- [ ] Probability basics: conditional probability, distributions, and expectation.
- [ ] Derivatives, gradients, and the intuition behind gradient descent.
- [ ] Practice: load a small dataset, clean it, summarise it, and visualise it.

Existing reference: [[python/PYTHON LANGUAGE|Python language]].

## 2. Machine learning basics

Suggested folder: `ai/machine-learning/`

- [ ] Supervised, unsupervised, and reinforcement learning: what problem each solves.
- [ ] Features, labels, preprocessing, and feature scaling.
- [ ] Train/validation/test splits and data leakage.
- [ ] Regression vs classification; linear and logistic regression.
- [ ] Decision trees and ensemble intuition.
- [ ] Loss functions, optimisation, and regularisation.
- [ ] Underfitting, overfitting, and bias–variance trade-offs.
- [ ] Evaluation: precision, recall, F1, confusion matrices, and regression errors.
- [ ] Cross-validation, baselines, and choosing metrics for the business problem.
- [ ] Practice: train a classifier, compare it with a baseline, and explain its mistakes.

## 3. Deep learning and transformers

Suggested folder: `ai/deep-learning/`

- [ ] Neural networks: layers, weights, biases, and activation functions.
- [ ] Forward passes, backpropagation intuition, batches, epochs, and learning rates.
- [ ] PyTorch basics: tensors, autograd, and a simple training loop.
- [ ] Embeddings as learned representations.
- [ ] Tokenisation, tokens, vocabulary, and positional information.
- [ ] Attention and self-attention: queries, keys, and values.
- [ ] Transformer blocks and encoder/decoder architectures.
- [ ] Next-token prediction and autoregressive generation.
- [ ] Pretraining, instruction tuning, and preference alignment at a high level.
- [ ] Practice: train a tiny neural network and draw how attention connects tokens.

## 4. Building with LLMs

Suggested folder: `ai/llm-applications/`

- [ ] Model selection: capabilities, context limits, quality, cost, and latency.
- [ ] Model API basics: messages, roles, streaming, and usage reporting.
- [ ] Prompt structure: instructions, context, examples, and output requirements.
- [ ] Temperature, top-p, output limits, and reproducibility limitations.
- [ ] Context windows, truncation, and conversation history management.
- [ ] Structured outputs, schemas, validation, and repair handling.
- [ ] Tool calling: the model proposes an action; the application validates and executes it.
- [ ] Hallucinations, uncertainty, grounding, and when the app should abstain.
- [ ] Practice: build a structured note summariser with schema validation and failure handling.

## 5. Embeddings and RAG

Suggested folder: `ai/rag/`

- [ ] Embedding models, similarity measures, and vector search.
- [ ] Document ingestion: parsing, cleaning, metadata, and access boundaries.
- [ ] Chunking strategies, overlap, and retrieval context size.
- [ ] Vector indexes and approximate nearest-neighbour search.
- [ ] Keyword vs semantic vs hybrid retrieval.
- [ ] Metadata filtering and reranking.
- [ ] RAG flow: retrieve → assemble context → generate → cite sources.
- [ ] Retrieval evaluation vs answer evaluation.
- [ ] Index updates, deletions, stale information, and unanswerable questions.
- [ ] Practice: build a question-answering app over selected vault notes with citations.

## 6. Workflows, agents, and MCP

Suggested folders: `ai/langgraph/`, `ai/agents/`, and `ai/mcp/`

- [ ] Deterministic workflows vs agents; when a simple workflow is enough.
- [ ] LangGraph state, nodes, edges, conditional routing, and reducers.
- [ ] Checkpoints, persistence, interrupts, and resuming a workflow.
- [ ] Conversation memory vs persistent user data vs retrieved knowledge.
- [ ] Tool contracts, timeouts, permission checks, and execution boundaries.
- [ ] Agent loops, stopping conditions, budgets, and failure recovery.
- [ ] Human review before actions with real-world side effects.
- [ ] MCP architecture: hosts, clients, servers, tools, resources, and prompts.
- [ ] MCP transport, authentication, and least-privilege tool access.
- [ ] Multi-agent coordination: benefits, costs, and when to avoid it.
- [ ] Practice: build a read-only learning assistant that searches notes and pauses for review before writing.

Existing reference: [[ai/langgraph/concepts/elements|LangGraph elements]].

## 7. Reliable AI applications

Suggested folder: `ai/production/`

- [ ] Define success criteria and maintain a representative evaluation dataset.
- [ ] Automated checks, human evaluation, and limitations of LLM-as-judge scoring.
- [ ] Prompt/model versioning and regression testing.
- [ ] Prompt injection, untrusted retrieved content, and tool-output validation.
- [ ] Sensitive data handling, secret management, and access control.
- [ ] Retries, backoff, rate limits, timeouts, and idempotency for tool actions.
- [ ] Token budgets, caching, batching, model routing, and cost tracking.
- [ ] Latency measurement, streaming, tracing, and observability.
- [ ] Fallbacks, graceful degradation, and user feedback.
- [ ] Serving models vs consuming model APIs; deployment trade-offs.
- [ ] Practice: add evaluations, tracing, cost limits, and failure tests to the vault Q&A app.

## 8. Advanced topics — choose when needed

Suggested folder: `ai/advanced/`

- [ ] Fine-tuning vs prompting vs RAG: choosing the right approach.
- [ ] Fine-tuning datasets, LoRA/QLoRA, and evaluation before and after training.
- [ ] Local models, quantisation, memory needs, and GPU/CPU trade-offs.
- [ ] Model licensing and dataset usage restrictions.
- [ ] Multimodal inputs: images, diagrams, audio, and video.
- [ ] Speech-to-text and text-to-speech workflows.
- [ ] Reasoning-model usage and inference-time cost/latency trade-offs.
- [ ] Practice: compare a local and hosted model on the same small evaluation set.

## 9. Build and teach milestones

Suggested folder: `ai/projects/`

- [ ] Dataset explorer: clean data, visualise it, and explain what it tells you.
- [ ] Small ML model: establish a baseline and analyse incorrect predictions.
- [ ] LLM note summariser: produce validated structured output.
- [ ] Vault Q&A: retrieve relevant notes and show verifiable citations.
- [ ] Learning assistant: use bounded tools and review checkpoints.
- [ ] Reliable application: measure quality, cost, latency, and failure behaviour.
- [ ] Pick one completed topic and create an Excalidraw explanation.
- [ ] Prepare a teaching outline: problem → analogy → diagram → demo → takeaway.
- [ ] Record a short explanation; use questions you struggle with to improve the notes.

---

## Useful starting references

- [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course)
- [PyTorch tutorials](https://pytorch.org/tutorials/)
- [Hugging Face learning courses](https://huggingface.co/learn)
- [LangGraph documentation](https://docs.langchain.com/oss/python/langgraph/overview)
- [MCP documentation](https://modelcontextprotocol.io/docs/getting-started/intro)

Back to [[index|Learnings]].
