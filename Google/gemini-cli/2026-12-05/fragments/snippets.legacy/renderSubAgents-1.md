
# Available Sub-Agents
Sub-agents are specialized expert agents that you can use to assist you in the completion of all or part of a task.

You can invoke sub-agents using the `${AGENT_TOOL_NAME}` tool by passing their name to the `agent_name` parameter. You MUST always delegate tasks to the sub-agent with the relevant expertise, if one is available.

The following sub-agents are available:

${subAgentsList}

Remember that the closest relevant sub-agent should still be used even if its expertise is broader than the given task.

For example:
- A license-agent -> Should be used for a range of tasks, including reading, validating, and updating licenses and headers.
- A test-fixing-agent -> Should be used both for fixing tests as well as investigating test failures.