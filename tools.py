import sympy as sp
import wikipedia
import re
import sys
import io

def calculator(expression: str) -> str:
    try:
        matches = re.findall(r'[0-9\.\+\-\*\/\(\)\s]+', expression)
        math_expr = max(matches, key=len).strip() if matches else expression.strip()
        result = sp.sympify(math_expr)
        result_value = float(result.evalf())
        return f"The answer is: {result_value}"
    except Exception as e:
        return f"Sorry, I couldn't calculate that. Error: {str(e)}"

def wiki(query: str) -> str:
    try:
        summary = wikipedia.summary(query, sentences=2)
        return f"Wikipedia: {summary}"
    except Exception as e:
        return f"Sorry, couldn't fetch Wikipedia info. Error: {str(e)}"

def python(code: str) -> str:
    try:
        prefixes = ["python code:", "run python:", "execute python:", "python:"]
        code_lower = code.lower()
        for prefix in prefixes:
            if code_lower.startswith(prefix):
                code = code[len(prefix):].lstrip()
                break
        old_stdout = sys.stdout
        sys.stdout = mystdout = io.StringIO()
        local_vars = {}
        exec(code, {}, local_vars)
        sys.stdout = old_stdout
        printed = mystdout.getvalue().strip()
        if printed:
            return f"Python print output: {printed}\nVariables: {local_vars if local_vars else 'None'}"
        else:
            return f"Python output (no print): {local_vars if local_vars else 'None'}"
    except Exception as e:
        sys.stdout = old_stdout
        return f"Sorry, Python execution failed. Error: {str(e)}"

def weather(city: str) -> str:
    return f"Demo weather: The weather in {city.strip()} is sunny!"

def reverse_string(text: str) -> str:
    return f"Reversed: {text[::-1]}"

TOOLS = {
    "calculator": calculator,
    "wiki": wiki,
    "python": python,
    "weather": weather,
    "reverse_string": reverse_string
}

def use_tool(tool_name: str, input_text: str) -> str:
    if tool_name in TOOLS:
        return TOOLS[tool_name](input_text)
    else:
        return f"Tool '{tool_name}' not found"
