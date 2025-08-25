# translator_tool.py
# Real-time English -> German translator.
# Uses deep-translator (GoogleTranslator). Falls back to Gemini if needed.

import os
from typing import Optional

from deep_translator import GoogleTranslator
import google.generativeai as genai

class Translator:
    def __init__(self, api_key: Optional[str] = None, model_name: str = "gemini-1.5-flash"):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        # Gemini is only needed for fallback
        if self.api_key:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel(model_name)
        else:
            self.model = None

    def translate_to_german(self, text: str) -> str:
        """
        Attempt translation via deep-translator (GoogleTranslator).
        If it fails (e.g., no internet), fall back to Gemini (if available).
        """
        try:
            return GoogleTranslator(source="en", target="de").translate(text)
        except Exception as e:
            # Fallback to Gemini if available
            if not self.model:
                return f"[Translation failed and no Gemini fallback available: {e}]"
            try:
                prompt = (
                    "Translate the following English text into German.\n"
                    "Rules:\n"
                    "- Return ONLY the German translation (no quotes/explanations).\n"
                    "- Preserve meaning and tone.\n\n"
                    f"Text: {text}"
                )
                resp = self.model.generate_content(prompt)
                return (resp.text or "").strip() or "[Empty translation from model]"
            except Exception as ge:
                return f"[Translation failed (both methods): {ge}]"
