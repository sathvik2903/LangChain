def human_approve(tool_name, tool_input):
    print(f"\n[Human Approval Required]")
    print(f"Proposed tool: {tool_name}")
    print(f"Proposed input: {tool_input}")
    decision = input("Approve this tool call? (y for yes, n for no, edit to modify input): ").strip().lower()
    if decision == 'y':
        return tool_input
    elif decision == 'edit':
        new_input = input("Enter revised tool input: ")
        return new_input
    else:
        print("Tool call rejected by human.")
        return None
