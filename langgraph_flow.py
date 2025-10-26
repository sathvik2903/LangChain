from tools import use_tool
from human_approval import human_approve

def langgraph_workflow(tool_name, tool_input):
    # Human approval step
    approved_input = human_approve(tool_name, tool_input)
    if approved_input is None:
        return "[Execution stopped: Human did not approve tool call.]"
    result = use_tool(tool_name, approved_input)
    return result
