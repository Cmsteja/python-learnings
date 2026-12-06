# Java threads

> [!summary] Quick takeaway
> Threads let work overlap. CPU cores limit how much CPU work runs at once. Virtual threads make waiting cheap, but database and downstream capacity still matter.

## Why this matters

Think of a restaurant:

- **Requests** are customers.
- **Dropwizard request threads** are waiters.
- **Platform threads** are actual workers.
- **The request queue** is customers waiting outside.
- **Virtual threads** are lightweight order tickets handled by a smaller worker pool.

When all request threads are waiting for a database or network response, new requests queue up even though the CPU may be mostly idle.

## Dropwizard threads

Usually, “DW threads” means Dropwizard’s Jetty HTTP worker threads.

```text
HTTP request
  → Jetty request queue
  → Jetty worker thread
  → Resource method
  → Service / database / downstream call
  → HTTP response
```

Settings to check include `maxThreads`, `minThreads`, and queue capacity. Configuration names and placement depend on the Dropwizard/Jetty version.

**Example capacity:** 200 maximum workers, 8 minimum workers, and a request queue of 1,024.

If all 200 workers are busy:

1. New requests enter the queue.
2. When the queue fills, requests are rejected or time out.
3. Latency can rise before CPU usage becomes high.

## JVM threads

“JVM threads” is the broader category. It includes:

- Jetty/Dropwizard request threads.
- Garbage collector and JIT compiler threads.
- Database connection-pool workers.
- Kafka consumers and scheduled executors.
- Application-created executor threads.
- Virtual-thread carrier threads.

Traditional Java threads are **platform threads**, generally mapped one-to-one to operating-system threads. They are relatively expensive in memory and scheduling overhead.

**Relationship:** every Dropwizard worker is a JVM thread, but not every JVM thread belongs to Dropwizard.

## Dedicated executors

Separate executors can isolate different kinds of work:

```java
ExecutorService paymentExecutor = Executors.newFixedThreadPool(20);
ExecutorService notificationExecutor = Executors.newFixedThreadPool(10);
```

This provides **bulkhead isolation**: slow notification calls cannot consume all payment-processing workers.

Useful boundaries include HTTP processing, database operations, external API calls, CPU-heavy calculations, background jobs, and Kafka consumers.

Each pool needs bounded capacity, timeouts, rejection handling, metrics, and clear ownership. Adding pools blindly creates more queues and makes failures harder to understand.

> [!note] Worker count versus queue capacity
> `newFixedThreadPool` bounds the worker count, but its task queue is unbounded. A production design may need an explicitly bounded queue too.

## Java 21 virtual threads

Virtual threads are lightweight JVM-managed threads:

```java
try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
    executor.submit(() -> callDownstreamService());
}
```

Many virtual threads run over a smaller number of platform threads called **carrier threads**.

```text
10,000 virtual threads
  → Small carrier-thread pool
  → OS threads and CPU cores
```

When a virtual thread performs supported blocking I/O:

```java
var response = httpClient.send(request, handler);
```

The JVM usually:

1. Unmounts the blocked virtual thread from its carrier.
2. Lets the carrier execute another virtual thread.
3. Remounts the original virtual thread after I/O completes.

A request waiting for a database or downstream API therefore does not occupy an OS thread for the entire waiting period.

### Why a small carrier pool works

Carriers are needed while virtual threads are actively executing code. An unmounted virtual thread waits as JVM-managed state rather than holding an OS thread.

Think of a bank employee processing other customers while one customer waits for approval, then returning when that approval arrives.

### How this helps queuing

| Platform-thread request pool | Virtual-thread request handling |
| --- | --- |
| 200 workers busy waiting: request 201 queues. | Blocked requests can unmount, freeing carriers for other requests. |
| Waiting occupies a scarce worker. | Waiting is cheaper for supported I/O. |

This is especially useful for **I/O-heavy applications**. Requests can still queue behind database connection pools, downstream limits, rate limiters, CPU, sockets, memory, semaphores, or explicit queues.

> [!important] Remember
> 10,000 virtual threads cannot make a 50-connection database pool execute more than 50 queries simultaneously.

### Where virtual threads do not help

They do not make CPU-bound work faster:

```java
while (true) {
    calculateHash();
}
```

Eight CPU cores still limit the CPU work that can execute in parallel.

In Java 21, a virtual thread can also hold a carrier when **pinned**, particularly during blocking operations inside `synchronized` blocks, native calls, or some library operations. Behaviour varies by JDK version, so check the runtime and dependencies.

## CPU cores and thread sizing

CPU cores limit how many threads can execute CPU work simultaneously, not how many threads can exist.

With eight cores:

- Roughly eight CPU-heavy threads can run in parallel, depending on hardware and scheduling.
- Hundreds of platform threads can exist while the OS switches between them.
- Thousands of virtual threads can exist, especially when mostly waiting on I/O.

Think of CPU cores as billing counters: 500 customers can be in the shop, but only around eight can be actively served by eight counters at once.

### Rules of thumb

For a platform-thread worker pool:

```text
CPU-bound: threads ≈ available CPU cores (sometimes cores + 1)
I/O-bound: threads ≈ cores × (1 + waiting time / processing time)
```

**Example:** eight cores, 90 ms waiting, and 10 ms computing:

```text
8 × (1 + 90 / 10) = 80 threads
```

Treat this as a starting estimate, then measure. It is not a virtual-thread count formula.

### Actual limits

| Platform threads | Virtual threads |
| --- | --- |
| Memory and thread stack size (`-Xss`) | Heap memory and concurrent request count |
| OS thread limits and container PID limits | Downstream capacity and database connection pool |
| CPU scheduling overhead | Carrier availability and pinning |

## Practical approach for Dropwizard

- Use virtual threads for blocking-I/O, request-per-thread workloads when your Dropwizard/Jetty version supports them.
- Keep database pools bounded and add downstream timeouts.
- Use semaphores or bulkheads for fragile dependencies.
- Keep CPU-heavy work on a bounded platform-thread executor.
- Monitor request concurrency, queue size, database pool usage, downstream latency, and carrier pinning.

**Remember:** virtual threads make waiting cheap. They do not make databases, downstream systems, or CPUs unlimited.

## To explore

- Semaphores.
