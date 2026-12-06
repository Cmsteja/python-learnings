# IntelliJ memory settings

> [!summary] Quick takeaway
> IntelliJ, the Maven importer, the compiler, and the Maven runner use separate processes. Increase memory for the process that is struggling.

## Why this matters

Think of separate counters in a bank branch. Giving more space to one counter does not help another crowded counter.

IntelliJ uses separate Java processes for different jobs, so changing the IDE heap alone does not fix every memory problem.

## Which setting controls what?

| Process | What it handles | Where to configure it |
| --- | --- | --- |
| IDE | Editor, indexing, completion, and UI | Help → Change Memory Settings |
| Maven importer | Reads `pom.xml`, resolves dependencies, and creates modules | Settings → Build Tools → Maven → Importing |
| Compiler | Compiles Java code through IntelliJ | Settings → Compiler → Shared build process heap size |
| Maven runner | Runs Maven commands such as `clean install` | Settings → Build Tools → Maven → Runner → VM Options |

## Settings used for the large repository

These values describe the setup recorded here, rather than a universal default.

| Setting | Value |
| --- | --- |
| IDE heap | 4,096 MB (`-Xmx4096m`) |
| Maven importer | `-Xmx4096m -XX:MaxMetaspaceSize=1g` |
| Compiler heap | 2,048 MB |
| Maven runner | `-Xmx4096m` |
| Importer and runner JDK | Java 17 |

> [!note] Memory limits
> These are maximum limits, not memory permanently consumed. The compiler heap setting does not control Maven dependency importing.

## What happened with the importer?

1. The importer had only **768 MB** of heap.
2. The large dependency tree exhausted that heap, causing `OutOfMemoryError`.
3. IntelliJ lost communication with the crashed importer.
4. The visible symptom was a **JRMP/EOF error**.

The recorded importer configuration was:

```text
-Xmx4096m -XX:MaxMetaspaceSize=1g
```

## JVM options explained

| Option | Meaning |
| --- | --- |
| `-Xmx4096m` | Maximum Java heap: 4 GB. |
| `-Xms512m` | Initial heap allocation: 512 MB. |
| `-XX:MaxMetaspaceSize=1g` | Maximum memory for loaded class metadata. Large dependency trees can load many classes. |

**Remember:** identify the struggling process first, then change its memory setting.
