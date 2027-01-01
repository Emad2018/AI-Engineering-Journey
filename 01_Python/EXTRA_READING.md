# Python Programming: Extra Reading

Short summaries of topics outside the core curriculum. No notebooks are planned for them.

## Fundamentals

- **Python Setup and Execution Model**: Source is compiled to bytecode and run by the interpreter.
- **Variables and Data Types**: Names are references to typed objects; mutability decides what can change in place.
- **Operators and Expressions**: Precedence, short-circuiting, and `is` (identity) versus `==` (equality).
- **Control Flow**: Branches, loops, `match`, and loop `else`.
- **Functions**: Positional and keyword arguments; beware mutable defaults.
- **Strings and Formatting**: Immutable Unicode text; prefer f-strings.
- **Scope and Namespaces**: Name lookup order: local, enclosing, global, built-in.

## Advanced Python

- **Memory Management and Garbage Collection**: Reference counting plus a collector for cycles.
- **Context Managers**: `with` guarantees cleanup, much like RAII.
- **Metaclasses and Descriptors**: Customise class creation and attribute access; mostly for framework authors.
- **Performance Profiling**: Measure with `timeit` and `cProfile` before optimising.

## Data Structures

- **Lists and Tuples**: Dynamic array versus immutable sequence.
- **Dictionaries and Hashing**: Hash table with average constant-time lookup; keys must be hashable.
- **Sets**: Unique hashable items with fast membership tests.
- **Collections Module**: `deque`, `Counter`, `defaultdict` and other specialised containers.
- **Stacks Queues and Heaps**: LIFO, FIFO and priority order; see `heapq`.
- **Trees and Graphs**: Hierarchies and networks, traversed by depth or breadth first.
- **Algorithm Complexity**: Big O describes how time and memory grow with input size.

## Object Oriented Programming

- **Classes and Objects**: State and behaviour bundled; instance versus class attributes.
- **Encapsulation and Properties**: `property` adds validation behind attribute syntax.
- **Inheritance and MRO**: The method resolution order decides which parent method runs.
- **Polymorphism and Protocols**: Duck typing: any object with the right methods works.
- **Abstract Base Classes**: Interfaces that refuse instantiation until methods exist.
- **Dunder Methods**: Hooks such as `__len__` that connect objects to Python syntax.
- **Dataclasses**: Generated initialiser and comparison for data-holding classes.
- **SOLID Principles**: Five guidelines for maintainable object-oriented design.

## Functional Programming

- **Pure Functions and Immutability**: No side effects makes code easier to test.
- **Lambdas and Higher Order Functions**: Functions passed and returned as values.
- **Map Filter Reduce**: Transform, select and combine sequences.
- **Comprehensions**: Compact construction of lists, sets and dictionaries.
- **Closures**: A function that remembers variables from its enclosing scope.
- **Functools and Itertools**: Caching, partial application and lazy iteration tools.

## Modules and Packages

- **Imports and Modules**: A module runs once and is cached in `sys.modules`.
- **Package Structure**: A `src/` layout keeps imports honest in tests.
- **Virtual Environments and Pip**: Isolated dependencies per project.
- **Packaging and Distribution**: `pyproject.toml` describes how to build and install.

## Error Handling

- **Exceptions Fundamentals**: `try`, `except`, `else`, `finally`; catch specific types.
- **Custom Exceptions**: Domain error types that callers can handle precisely.
- **Error Handling Patterns**: Retry, fallback and exception chaining.
- **Logging and Debugging**: Levelled logs with `logging`; step through with `pdb`.

## File Handling

- **Reading and Writing Text Files**: Use `with` and state the encoding.
- **CSV JSON and YAML**: Common data and configuration formats; load YAML safely.
- **Pathlib and Filesystem**: Object-based, portable path handling.
- **Binary Files and Serialization**: Never unpickle data you do not trust.

## Iterators and Generators

- **Iterator Protocol**: `__iter__` and `__next__` power every `for` loop.
- **Generator Pipelines**: Chain lazy stages to stream large data.

## Decorators

- **Decorators with Arguments**: A factory that returns a decorator.
- **Class Decorators**: Modify or register a class when it is defined.
- **Practical Decorator Recipes**: Timing, retry and caching wrappers.

## Async Programming

- **Coroutines Tasks and Event Loop**: Tasks schedule coroutines cooperatively on one thread.
- **Async IO and HTTP Clients**: Run many network requests concurrently.
- **Async Patterns and Pitfalls**: Blocking calls stall the loop; limit concurrency.

## Type Hints

- **Generics and TypeVars**: Types that stay linked between inputs and outputs.
- **Protocols and Structural Typing**: Static duck typing.
- **Static Analysis with Mypy**: Finds type errors without running the code.

## Testing

- **Unit Testing with Unittest**: The standard library's class-based test framework.
- **Fixtures and Parametrization**: Reusable setup and table-driven tests.
- **Mocking**: Replace external dependencies with controlled fakes.

## Design Patterns

- **Creational Patterns**: Factory, builder and singleton.
- **Structural Patterns**: Adapter, facade and decorator.
- **Behavioral Patterns**: Strategy, observer and command.
- **Patterns for ML Systems**: Pipelines, registries and swappable model interfaces.

[Back to Python Programming](README.md)
