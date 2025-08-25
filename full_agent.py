# full_agent.py

import os
import re
from datetime import datetime
import google.generativeai as genai

from calculator_tool import Calculator
from translator_tool import Translator
from dotenv import load_dotenv

# Load .env file automatically
load_dotenv()

# -----------------------------
# Setup Gemini API
# -----------------------------
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("⚠️ Please set GEMINI_API_KEY environment variable")

genai.configure(api_key=API_KEY)

# Instantiate tools
calculator = Calculator()
translator = Translator()

# -----------------------------
# Helper Functions
# -----------------------------
def ask_gemini(prompt):
    """Query Gemini for general answers"""
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(prompt)
    return response.text.strip() if response and response.text else "No answer."

def strip_int(val):
    """Format integers cleanly (avoid showing .0 for floats)"""
    return int(val) if isinstance(val, float) and val.is_integer() else val

# -----------------------------
# Core Logic: Parse and Execute
# -----------------------------
def parse_and_execute(query: str):
    steps = []

    # --- Translation ---
    if "translate" in query.lower():
        match = re.search(r"translate '(.*?)' into german", query.lower())
        if match:
            text = match.group(1).title()
            result = translator.translate_to_german(text)
            steps.append(f"Step (translation): \"{text}\" → \"{result}\"")

    # --- Calculator: Addition ---
    if "add" in query.lower():
        match = re.search(r"add (\d+) and (\d+)", query.lower())
        if match:
            a, b = int(match.group(1)), int(match.group(2))
            res = calculator.add(a, b)
            steps.append(f"Step (calculator): {a} + {b} = {strip_int(res)}")

    # --- Calculator: Subtraction ---
    if "subtract" in query.lower():
        match = re.search(r"subtract (\d+) from (\d+)", query.lower())
        if match:
            a, b = int(match.group(2)), int(match.group(1))
            res = calculator.subtract(a, b)
            steps.append(f"Step (calculator): {a} - {b} = {strip_int(res)}")

    # --- Calculator: Multiplication ---
    if "multiply" in query.lower():
        match = re.search(r"multiply (\d+) and (\d+)", query.lower())
        if match:
            a, b = int(match.group(1)), int(match.group(2))
            res = calculator.multiply(a, b)
            steps.append(f"Step (calculator): {a} × {b} = {strip_int(res)}")

    # --- Calculator: Division ---
    if "divide" in query.lower():
        match = re.search(r"divide (\d+) and (\d+)", query.lower())
        if match:
            a, b = int(match.group(1)), int(match.group(2))
            res = calculator.divide(a, b)
            steps.append(f"Step (calculator): {a} ÷ {b} = {res}")

    # --- Calculator: Power ---
    if "power" in query.lower() or "^" in query:
        match = re.search(r"(\d+)\^(\d+)", query) or re.search(r"power (\d+) (\d+)", query.lower())
        if match:
            a, b = int(match.group(1)), int(match.group(2))
            res = calculator.power(a, b)
            steps.append(f"Step (calculator): {a}^{b} = {strip_int(res)}")

    # --- Calculator: Square Root ---
    if "sqrt" in query.lower() or "square root" in query.lower():
        match = re.search(r"sqrt (\d+)", query.lower()) or re.search(r"square root of (\d+)", query.lower())
        if match:
            a = int(match.group(1))
            res = calculator.sqrt(a)
            steps.append(f"Step (calculator): √{a} = {res}")

    # --- Calculator: Modulus ---
    if "modulus" in query.lower() or "remainder" in query.lower():
        match = re.search(r"modulus of (\d+) and (\d+)", query.lower()) or re.search(r"remainder of (\d+) and (\d+)", query.lower())
        if match:
            a, b = int(match.group(1)), int(match.group(2))
            res = calculator.modulus(a, b)
            steps.append(f"Step (calculator): {a} % {b} = {res}")

    # --- Knowledge (predefined) ---
    if "capital of france" in query.lower():
        steps.append("Step (knowledge): The capital of France is Paris.")
    if "capital of italy" in query.lower():
        steps.append("Step (knowledge): The capital of Italy is Rome.")
    if "distance between earth and mars" in query.lower():
        steps.append("Step (knowledge): The average distance is about 225 million km.")

    # --- If no match, ask Gemini ---
    if not steps:
        res = ask_gemini(query)
        steps.append(f"Step (gemini): {res}")

    # Final formatted output
    return "\n".join(f"- {s}" for s in steps)

# -----------------------------
# Example Run (Interactive)
# -----------------------------
if __name__ == "__main__":
    print("🤖 Smart Assistant is running... (type 'exit' to quit)\n")
    while True:
        query = input("You: ")
        if query.lower() in ["exit", "quit"]:
            print("Assistant: Goodbye 👋")
            break
        response = parse_and_execute(query)
        print("Assistant:\n" + response + "\n")
