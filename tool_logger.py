import datetime

def log_tool_call(tool, user_input, reason, result):
    with open("tool_calls.log", "a", encoding="utf-8") as f:
        f.write(f"{datetime.datetime.now()} | TOOL: {tool} | INPUT: {user_input} | REASON: {reason} | RESULT: {result[:100]}\n")
