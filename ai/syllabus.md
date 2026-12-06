# AI — application engineering learning plan

Build and evaluate useful AI features as a backend engineer. Tick an item after explaining and demonstrating it. Start with model APIs; model training is optional.

## Understand the building blocks

- [ ] Understand training vs inference, tokens, context limits, embeddings, and transformer intuition.
- [ ] Choose models using quality, latency, cost, and privacy requirements.
- [ ] Use prompts, structured outputs, validation, and streaming; understand hallucinations and uncertainty.

## Build grounded applications

- [ ] Implement RAG: ingestion, chunking, metadata/access filters, retrieval, and citations.
- [ ] Compare keyword, vector, and hybrid search; measure retrieval separately from answer quality.
- [ ] Handle stale content, deletions, and questions the source material cannot answer.

## Workflows and tools

- [ ] Choose deterministic workflows vs agents; define state, tool contracts, and stopping conditions.
- [ ] Use LangGraph checkpoints and review steps when resumable workflows need them.
- [ ] Understand MCP hosts/clients/servers, authentication, and tool permissions.
- [ ] Bound tool execution with timeouts, budgets, idempotency, and human review where needed.

## Make it reliable

- [ ] Maintain representative evaluations and check regressions when prompts/models change.
- [ ] Handle prompt injection, sensitive data, untrusted outputs, and access boundaries.
- [ ] Measure cost/latency, trace failures, and add rate-limit handling and graceful fallbacks.

## Demonstrate it

- [ ] Build vault Q&A with citations, an evaluation set, and measured cost/latency.
- [ ] Add one bounded tool workflow and explain the design using Excalidraw and a demo.

Later, only when needed: ML maths/training, fine-tuning, local models, multimodal inputs, and multi-agent systems.

Reference: [[ai/langgraph/concepts/elements|LangGraph elements]]. Related: [[python/syllabus|Python]], [[databases/vector/pgvector/syllabus|pgvector]].

[LangGraph docs](https://docs.langchain.com/oss/python/langgraph/overview) · [MCP docs](https://modelcontextprotocol.io/docs/getting-started/intro) · [Hugging Face courses](https://huggingface.co/learn)

Back: [[index|Learnings]].
