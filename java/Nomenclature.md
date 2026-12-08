
- semaphores:
- static:
- volatile
- synchronized


| Keywords     | Definition                                                                                                                                                                                                                                                         |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| static       | A `static` field belongs to the **class**, not to any individual object instance.                                                                                                                                                                                  |
| volatile     | A `volatile` field modifier ensures threads read the latest value from shared memory and write updates out immediately, with ordering guarantees (happens-before) around those reads and writes. It does **not** make compound operations (like `count++`) atomic. |
| synchronized |  `synchronized` is not a variable keyword—it is a **mutual-exclusion lock** on a method or block that prevents concurrent threads from running the guarded code at the same time and flushes/reloads memory visibility across lock release and acquire.            |
| seamaphores  |                                                                                                                                                                                                                                                                    |

In **Java**, `volatile` and `synchronized` do not create variables or allocate memory themselves—they are **modifiers/synchronization constructs** applied to variables or code blocks. **`static`** is the keyword that actually changes variable creation and lifecycle.

  

Below is how each works in the **JVM**, including creation timing and where memory lives.

### 1. `static` (Class-Level Lifecycle)

- **Definition:** A `static` field belongs to the **class**, not to any individual object instance.
    
- **When creation & initialization happen:**
    
    1. **Class loading & linking:** When the JVM loads and links the class (typically on first active use, such as referencing a `static` field/method or instantiating the class), the `static` field slot is prepared in the class metadata/static storage and given its default value (`0`, `false`, `null`).
        
    2. **Class initialization (`<clinit>`):** Explicit initializers (`static int x = 10;`) and `static` blocks run once when the class is initialized. Because class loading is lazy in the JVM, it does **not** happen at the very start of the entire program for every class—only when that class is loaded/initialized.
        
- **Where it is stored:**
    
    - The **class metadata** (field descriptors, bytecode, constant pool) lives in **Metaspace** (off-heap native memory in modern JVMs).
        
    - In HotSpot JVM, `static` field values live in the **heap** inside the `java.lang.Class` mirror object (or static storage managed by the runtime), while a local/instance reference _to_ an object still points to that object in the **heap**. The **stack** only holds local method variables and call frames, not `static` fields.
        

### 2. `volatile` (No Separate Creation or Heap/Stack Rule of Its Own)

- **Definition:** A `volatile` field modifier ensures threads read the latest value from shared memory and write updates out immediately, with ordering guarantees (happens-before) around those reads and writes. It does **not** make compound operations (like `count++`) atomic.
    
- **When creation & initialization happen:** Identical to a normal field:
    
    - If `static volatile`: created and initialized with the **class** during class loading and initialization.
        
    - If non-`static` `volatile` (instance field): created **when an object instance is allocated** (`new MyClass()`) and initialized in the constructor / field initializer.
        
- **Where it is stored:** Wherever that underlying field is stored—in the **heap** (either on the object instance in the heap or on the `Class` object/static storage in the heap). Local variables inside a method frame on the **stack** cannot be declared `volatile`.
    

### 3. `synchronized` (Lock Monitor, Not a Variable)

- **Definition:** `synchronized` is not a variable keyword—it is a **mutual-exclusion lock** on a method or block that prevents concurrent threads from running the guarded code at the same time and flushes/reloads memory visibility across lock release and acquire.
    
- **When creation & initialization happen:**
    
    - Every Java object has an associated **monitor** (lock state in its object header, lazily inflated/managed by the JVM when contended).
        
    - For an **instance** `synchronized` method or `synchronized (obj)` block, the lock is tied to that **object instance** (created on the **heap** via `new`).
        
    - For a **`static` `synchronized`** method or `synchronized (MyClass.class)` block, the lock is tied to the **`java.lang.Class` object** (created when the class is loaded).
        
- **Where it is stored:** Lock/monitor metadata is tracked via the target object's **object header** (and JVM runtime monitor structures), while any variables read or mutated inside the `synchronized` block follow their own normal rules:
    
    - **Local primitives / object references** live in the thread's **stack** frame.
        
    - **Objects and instance/static fields** live in the **heap** (with class metadata in **Metaspace**).
        

### Summary: Creation & Memory Location

|**Construct**|**Created When?**|**Primary Storage Location**|
|---|---|---|
|**Instance field** (`volatile` or normal)|When `new` allocates the object|**Heap** (inside the object instance)|
|**`static` field** (`volatile` or normal)|When the **class** is loaded & initialized (not necessarily program start)|**Heap** (static field storage / `Class` mirror); class metadata in **Metaspace**|
|**Local variable inside method**|Each time the method frame is pushed|**Thread Stack** (primitives directly; object references pointing to **Heap**)|
|**`synchronized` monitor**|Tied to an instance or `Class` object (monitor state managed on demand)|**Heap** (object header) + JVM monitor structures|


### 4. Seamaphore
A **semaphore** is a concurrency control primitive that uses an internal counter (often called **permits**) to limit or coordinate how many threads or processes access a shared resource at the same time.
- **Acquire / Wait (`acquire()` / `P`):** Decrements the permit count if greater than 0; if the count is 0, the calling thread waits (blocks or yields) until a permit becomes available.
- **Release / Signal (`release()` / `V`):** Increments the permit count and wakes a waiting thread if one is queued.


```
================================================================================ QUICK CHEAT SHEET ================================================================================ 
* static -> Who owns it? The Class (not each object). Stored on Heap (value) & Metaspace (class metadata). 

* volatile -> How is it read/written across threads? Fresh read/write + ordering (NOT atomic for `i++`). Stored on Heap with field. 

* synchronized -> Who enters the critical section? 1 thread at a time via object/Class monitor lock + visibility. 
  
* semaphore -> How many can pass at once? Up to N permits via acquire/release (release in `finally`).
```
