import re

def decide_tool_and_reason(user_input: str):
    user_input_lower = user_input.lower()

    # Math calculation first
    if re.search(r"\d+\s*[\+\-\*\/]\s*\d+", user_input_lower):
        return "calculator", "Detected mathematical expression; using calculator tool.", user_input

    # Expanded Wikipedia/info triggers
    wiki_keywords = [
        "wikipedia", "wiki", "who is", "what is", "history of", "search", "tell me about",
        "bio of", "biography of", "explain", "define", "information about", "details about"
    ]
    if any(keyword in user_input_lower for keyword in wiki_keywords):
        return "wiki", "Query is informational; using Wikipedia search.", user_input

    # Star counting
    if "how many" in user_input_lower and "*" in user_input:
        match = re.search(r'(["\'])(.*?)(["\'])', user_input)
        if match:
            actual_string = match.group(2)
            generated_code = f'print("{actual_string}".count("*"))'
            return "python", "Using Python to count stars in string.", generated_code
        else:
            generated_code = f'print("{user_input}".count("*"))'
            return "python", "Using Python to count stars in query text.", generated_code

    # Explicit python code
    if any(word in user_input_lower for word in ["python code", "run python", "execute python", "python:", "print(", "def "]):
        return "python", "Detected Python code; using code interpreter.", user_input

    # Weather
    if any(word in user_input_lower for word in ["weather", "temperature", "forecast"]):
        return "weather", "Detected weather question; using weather tool.", user_input

    # Reverse string
    if "reverse" in user_input_lower or "backwards" in user_input_lower:
        return "reverse_string", "Detected string reverse request; using string tool.", user_input

    return None, "No tool needed; will answer using LLM only.", None

def agent_handle_query(user_input: str):
    tool, reason, tool_input = decide_tool_and_reason(user_input)
    if tool:
        return "", tool, reason, tool_input
    return "", None, reason, None
