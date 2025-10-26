import os
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding='utf-8')
else:
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.detach(), encoding='utf-8')

from dotenv import load_dotenv
from langchain_cohere import ChatCohere
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from memory import SimpleMemory
from tool_logger import log_tool_call
from tools import use_tool
from human_approval import human_approve
from agent import agent_handle_query

load_dotenv()

class LangChainChatbot:
    def __init__(self):
        self.llm = ChatCohere(
            cohere_api_key=os.getenv("COHERE_API_KEY"),
            model="command-a-03-2025",
            temperature=0.7,
        )
        print("🤖 Using Cohere AI Chat Model (command-a-03-2025)")
        self.memory = SimpleMemory()
        self.system_prompt = (
            "You are a helpful AI assistant. You can answer questions and use tools when needed.\n"
            "Available tools:\n"
            "- calculator: For math problems.\n"
            "- wiki: For Wikipedia web search.\n"
            "- python: For running simple Python code expressions.\n"
            "- weather: For weather info.\n"
            "- reverse_string: To reverse text strings.\n"
            "Respond conversationally and state tool use when required."
        )

    def chat(self, user_input: str) -> str:
        self.memory.add_message("user", user_input)
        messages = [SystemMessage(content=self.system_prompt)]
        for msg in self.memory.get_recent_history(6):
            if msg["role"] == "user":
                messages.append(HumanMessage(content=msg["content"]))
            else:
                messages.append(AIMessage(content=msg["content"]))
        agent_response, tool_name, reason, tool_input = agent_handle_query(user_input)
        if tool_name:
            approved_input = human_approve(tool_name, tool_input if tool_input else user_input)
            if approved_input is None:
                response_text = "[Tool call rejected by human reviewer.]"
            else:
                tool_result = use_tool(tool_name, approved_input)
                log_tool_call(tool_name, approved_input, reason, tool_result)
                response_text = f"{reason}\n\nResult:\n{tool_result}"
        else:
            response = self.llm.invoke(messages)
            ai_response = response.content if hasattr(response, "content") else str(response)
            response_text = ai_response
        self.memory.add_message("assistant", response_text)
        return response_text

def main():
    print("🤖 LangChain Chatbot (Cohere AI command-a-03-2025 + Multi-tool + Human approval)")
    print("=" * 60)
    print("Ask me anything! Type 'quit' to exit.")
    print("=" * 60)
    chatbot = LangChainChatbot()
    while True:
        try:
            user_input = input("\nYou: ").strip()
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("Goodbye! 👋")
                break
            if not user_input:
                continue
            print("Bot:", chatbot.chat(user_input))
        except KeyboardInterrupt:
            print("\nGoodbye! 👋")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
