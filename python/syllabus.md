# Python — SDE-2/3 learning plan

For a backend engineer moving from Java to Python: focus on Python's behaviour, idiomatic design, and reliable applications. Pick one section at a time. Tick a topic after explaining it and demonstrating it with code.

## 1. Understand Python's behaviour

- [ ] Object references, identity vs equality, mutability, and shallow vs deep copying.
- [ ] Functions: keyword arguments, unpacking, closures, and mutable default-argument pitfalls.
- [ ] Lists/dicts/sets: hashing, complexity, comprehensions, and choosing standard-library collections.
- [ ] Iterators and generators: lazy processing, one-pass consumption, and memory trade-offs.

## 2. Design idiomatic Python

- [ ] Dataclasses and composition; use protocols for contracts instead of copying Java class hierarchies.
- [ ] Type hints and static checking vs runtime validation at input boundaries.
- [ ] Exceptions and context managers: meaningful failures, cleanup, and avoiding swallowed errors.
- [ ] Modules/packages, import behaviour, dependency boundaries, and circular-import prevention.

## 3. Concurrency and reliable I/O

- [ ] Choose threads, processes, or `asyncio` by workload; understand your runtime's GIL behaviour.
- [ ] Async tasks: avoid blocking the event loop; handle cancellation, timeouts, and bounded concurrency.
- [ ] HTTP integrations: pagination, rate limits, retry safety, idempotency, and resumable jobs.
- [ ] Files/SQL: resource lifecycle, parameterised queries, transactions, and partial failures.

## 4. Build, verify, and explain

- [ ] Reproducible environments with `venv` and `pyproject.toml`; automate lint/type/test checks.
- [ ] Use pytest fixtures and parametrisation to test business rules and dependency failures.
- [ ] Diagnose with tracebacks, debugger, and profiling before optimising.
- [ ] Build one typed CLI or AI integration with tests and bounded I/O; explain a Python-specific trade-off using a diagram.

Learn later when needed: advanced decorators/metaclasses, data-science libraries, and framework-specific internals.

Notes: [[python/PYTHON LANGUAGE|Python language]], [[python/PYTHON CODE BLOCKS|Code patterns]]. Related: [[ai/syllabus|AI]].

[Python documentation](https://docs.python.org/3/) · [Packaging guide](https://packaging.python.org/en/latest/) · [pytest docs](https://docs.pytest.org/en/stable/)

Back: [[index|Learnings]].
