# AI Agents: Extra Reading

Short summaries of topics outside the core curriculum. No notebooks are planned for them.

## Agent Fundamentals

- **What is an AI Agent**: A model that chooses actions in a loop to reach a goal.
- **Agents vs Workflows**: Fixed steps are safer when the path is known.

## Agent Architectures

- **Plan and Execute**: Plan first, then carry out the steps.
- **Reflection Agents**: Critique and revise their own output.
- **Router and Orchestrator Patterns**: Direct work to the right handler.
- **Agent Architecture Comparison**: Use the simplest design that meets the goal.

## Tool Calling

- **Designing Tools**: Clear names, narrow inputs and useful errors.
- **Tool Error Handling**: Timeouts, retries and messages the model can act on.

## Function Calling

- **Function Calling Fundamentals**: The model returns a structured call that your code runs.
- **JSON Schema Definitions**: Describe and validate tool arguments.
- **Parallel Function Calls**: Several calls in one turn, only if independent.

## Agent Memory

- **Short Term Memory**: The conversation held in context.
- **Long Term Memory**: Facts stored outside the model and retrieved later.

## Planning and Reasoning

- **Task Decomposition**: Split a goal into checkable steps.
- **Planning Strategies**: Plan up front or step by step.
- **Tree of Thoughts**: Explore and score several reasoning paths.
- **Self Correction**: Use feedback from tests or tools to fix output.

## Multi Agent Systems

- **Multi Agent Fundamentals**: Several agents with separate roles, at higher cost.
- **Supervisor and Hierarchical Patterns**: A coordinator delegates to workers.
- **Agent Communication**: Shared state or messages between agents.
- **Human in the Loop**: Require approval for risky actions.

## Agent Frameworks

- **Agent Framework Landscape**: Libraries that provide the loop, tools and state.
- **AutoGen**: Microsoft's conversation-based multi-agent framework.
- **CrewAI**: Role-based agent teams.
- **Agent Framework Comparison**: Compare on control, observability and maintenance.

## LangChain

- **LangChain Fundamentals**: Building blocks for LLM applications.
- **Chains and LCEL**: Compose steps into pipelines.
- **LangChain Retrievers**: A common interface for document search.
- **LangChain Tools and Agents**: Give models tools through LangChain.

## LangGraph

- **State and Graphs**: Nodes read and update shared state.
- **Conditional Edges and Cycles**: Branch and loop based on state.
- **Persistence and Checkpoints**: Save state so a run can resume.

## Agentic RAG

- **Agentic RAG Fundamentals**: The agent decides when and what to retrieve.
- **Corrective RAG**: Grade retrieved documents and search again if poor.
- **Self RAG**: The model judges when to retrieve and checks its answer.
- **Multi Source Retrieval Agents**: Route queries to different knowledge sources.

## Agent Evaluation

- **Trajectory Evaluation**: Judge the steps taken, not only the result.

## Agent Security

- **Indirect Prompt Injection**: Hostile instructions hidden in retrieved content.
- **Permissions and Sandboxing**: Least privilege and isolated execution.

[Back to AI Agents](README.md)
