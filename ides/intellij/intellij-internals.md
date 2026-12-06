IntelliJ uses separate Java processes for different jobs. Think of them as separate counters in a bank branch. Giving more space to one counter does not help another crowded counter.
MAIN MEMORY SETTINGS
1. IDE HEAP
   Controls memory for IntelliJ itself: editor, indexing, code completion, UI.
   Location: Help > Change Memory Settings
   Example:
   -Xmx4096m
   This means IntelliJ can use up to 4 GB.
2. MAVEN IMPORTER HEAP
   Controls the process that reads pom.xml, resolves dependencies, and creates IntelliJ modules.
   Location: Settings > Build Tools > Maven > Importing
   For this repository:
   -Xmx4096m -XX:MaxMetaspaceSize=1g
   Your importer had only 768m. The huge dependency tree exhausted it, causing OutOfMemoryError. The displayed JRMP/EOF error appeared because IntelliJ lost communication with the crashed importer.
3. COMPILER HEAP
   Controls memory used when IntelliJ compiles Java code.
   Location: Settings > Compiler > Shared build process heap size
   Suggested:
   2048
   This does not control Maven dependency importing.
4. MAVEN RUNNER MEMORY
   Controls Maven commands started through IntelliJ, such as clean install.
   Location: Settings > Build Tools > Maven > Runner > VM Options
   Example:
   -Xmx4096m
   OPTIONS EXPLAINED
   -Xmx4096m
   Maximum Java object memory: 4 GB.
   -Xms512m
   Initial memory reserved when the process starts: 512 MB.
   -XX:MaxMetaspaceSize=1g
   Maximum memory for loaded class information. Large dependency trees load many classes.
   RECOMMENDED
   IDE heap:              4096 MB
   Maven importer:        -Xmx4096m -XX:MaxMetaspaceSize=1g
   Compiler heap:         2048 MB
   Maven runner:          -Xmx4096m
   Importer/Runner JDK:   Java 17
   These are maximum limits, not memory permanently consumed.