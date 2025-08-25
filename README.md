# Smart Assistant 🤖

A Python-based text  assistant powered by **Google Gemini API**.  
The assistant can answer general knowledge questions, perform calculations, and translate text in real time.  

---

## 🚀 Features
- Step-by-step general answers with **Gemini 1.5**
- Complete Calculator (add, subtract, multiply, divide, modulo, power, square root, etc.)
- Real-time Translator (English → German, and extendable to other languages)
- Simple modular design (`full_agent.py`, `calculator_tool.py`, `translator_tool.py`)

---

## 🛠️ Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/smart-assistant.git
cd smart-assistant
2. Create Virtual Environment (recommended)
python -m venv venv
venv\Scripts\activate   # On Windows
source venv/bin/activate  # On Linux/Mac

3. Install Dependencies
pip install -r requirements.txt

4. Set up Environment Variables

Create a .env file in the root directory and add your Google Gemini API key:

GEMINI_API_KEY=your_api_key_here


⚠️ Replace your_api_key_here with your actual Gemini API key.

▶️ Run the Assistant
python full_agent.py

🧪 Example Usage
General Knowledge
You: What is the capital of France?
Assistant: The capital of France is Paris.

Calculator
You: Divide 12 by 4
Assistant: 12 ÷ 4 = 3

Translator
You: Translate "Sunshine" into German
Assistant: Sonnenschein

📌 Requirements

Python 3.10+ (tested with Python 3.13)

Packages:

google-generativeai

python-dotenv

Install all at once:

pip install google-generativeai python-dotenv

⚙️ Configuration

Default model:

model = genai.GenerativeModel("gemini-1.5-flash")


To improve reasoning, switch to:

model = genai.GenerativeModel("gemini-1.5-pro")
