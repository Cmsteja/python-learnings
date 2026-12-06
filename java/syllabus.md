# Java — SDE-2/3 learning plan

Focus on designing and running reliable backend services. Tick an item after explaining the trade-off and demonstrating it. Pick one section at a time.

## Domain and code design

- [ ] Model entities, value objects, invariants, and consistency boundaries before APIs.
- [ ] Use immutability and clear contracts; choose composition, records, factories, and builders where useful.
- [ ] Understand collection costs, equality/hash contracts, generics, and stream pitfalls.
- [ ] Design meaningful domain errors and resource cleanup; handle money with explicit precision/rounding.

## Concurrency and JVM

- [ ] Diagnose races, visibility issues, deadlocks, and contention; choose locks or atomics appropriately.
- [ ] Design bounded executors with timeouts, cancellation, backpressure, and downstream isolation.
- [ ] Compare virtual threads and platform threads for your JDK and workload.
- [ ] Investigate latency/memory using thread dumps, heap analysis, GC evidence, and JFR.

## Dropwizard services

- [ ] Define domain/service/resource boundaries, validated API contracts, and lifecycle management.
- [ ] Design transaction and connection-pool boundaries; handle partial failures and duplicate requests.
- [ ] Apply safe retries, idempotency, authentication/authorisation, and external-call timeouts.
- [ ] Add useful health checks, metrics, structured logs, and correlation IDs.

## Demonstrate it

- [ ] Build a booking service; test concurrent booking, retries, and persistence failure paths.
- [ ] Diagnose one bottleneck with measurements and explain the fix using a diagram.

Notes: [[java/threads|Threads]], [[java/Nomenclature|Nomenclature]]. Related: [[databases/syllabus|Databases]].

[Java learning](https://dev.java/learn/) · [Dropwizard documentation](https://www.dropwizard.io/en/stable/)

Back: [[index|Learnings]].
