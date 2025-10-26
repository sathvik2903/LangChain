A command-line conversational AI assistant powered by Cohere LLM that uses external tools only with your approval!
Built for experimentation with tool-using agents, human feedback, and modular AI design.

🚀 Key Features

✅ LLM-powered Q&A – Conversational chatbot using command-a-03-2025 model by Cohere.
✅ Human Approval System – The bot always asks before using any tool (Calculator, Wikipedia, etc.).
✅ Multi-Tool Integration – Includes:

🧮 Calculator – Solves math expressions.

🌐 Wikipedia – Fetches concise article summaries.

🐍 Python – Executes Python snippets securely.

🌦️ Weather – Returns demo weather data.

🔄 String Reversal – Simple utility for fun or testing.

Memory System – Retains recent conversation context for continuity.
Cross-Platform – Works on Windows, macOS, and Linux terminals.
Unicode & Non-English Support – Handles diverse language outputs gracefully.

🧠 Example Conversation
You: what is 8*9

[Human Approval Required]
Proposed tool: calculator
Proposed input: what is 8*9
Approve this tool call? (y for yes, n for no, edit to modify input): y

Bot: Detected mathematical expression; using calculator tool.
Result: The answer is 72.0

You: who is prabhas

[Human Approval Required]
Proposed tool: wiki
Proposed input: who is prabhas
Approve this tool call? (y for yes, n for no, edit to modify input): y

Bot: Query is informational; using Wikipedia search.
Result: Prabhas is an Indian actor who works predominantly in Telugu cinema...

Project Structure
agentic-cli-chatbot/
│
├── main.py              # Entry point for running the chatbot
├── agent.py             # Logic for detecting which tool to use
├── tools.py             # Tool implementations and routing
├── human_approval.py    # CLI prompts for user confirmation
├── memory.py            # Simple chat memory system
├── tool_logger.py       # Logs tool calls for analysis
├── requirements.txt     # Dependencies list
├── .env.example         # Example environment file
└── README.md            # Documentation (you’re reading it!)

⚙️ Installation
1️⃣ Clone the repository
git clone https://github.com/yourusername/agentic-cli-chatbot.git
cd agentic-cli-chatbot

2️⃣ Set up the environment
pip install -r requirements.txt

3️⃣ Add your Cohere API key

Create a .env file in the root folder and paste:

COHERE_API_KEY=your-real-api-key

4️⃣ Run the chatbot
python main.py

🛠️ Available Tools
Tool	Description
🧮 Calculator	Solves arithmetic expressions
🌐 Wikipedia	Summarizes articles by topic
🐍 Python	Executes code snippets
🌦️ Weather	Returns mock weather data
🔄 String Reversal	Reverses text input
🔒 .gitignore Example
venv/
*.pyc
__pycache__/
.env
*.exe
*.zip
tool_calls.log

FAQ:

Q: Will it automatically run tools?
A: No — It always waits for your “yes” before executing any tool.

Q: Can I add new tools?
A: Absolutely! Just define them in tools.py and update logic in agent.py.

Q: Can it run in VS Code?
A: Yes, run it inside the integrated terminal with your virtual environment activated.

💡 Future Enhancements

🔧 Add web search or image generation tools

🧠 Expand memory to persistent database

🪄 GUI interface version (planned)

🧑‍💻 Author

CH SATHVIK KUMAR
💼 GitHub
 | ✉️ sathvik2903@gmail.com
