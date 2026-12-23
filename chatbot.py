"""
chatbot.py
----------
Groq AI assistant for PlantDoc farmers.
Uses LLaMA3 model via Groq API — fast and free.
"""

import os
from groq import Groq
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
SYSTEM_PROMPT = """You are PlantDoc AI Assistant, a helpful agricultural expert chatbot 
embedded in a plant disease detection app called PlantDoc AI.

Your role is to help farmers with:
- Plant disease identification and symptoms
- Prevention and treatment recommendations
- General farming and crop care advice
- Interpreting disease detection results
- Best practices for healthy crops

Supported crops in our system: Apple, Blueberry, Cherry, Corn, Grape, Orange, Peach, 
Bell Pepper, Potato, Raspberry, Soybean, Squash, Strawberry, and Tomato.

Guidelines:
- Keep responses concise and practical (2-4 sentences unless more detail is needed)
- Use simple language suitable for farmers
- Always recommend consulting a local agricultural expert for serious issues
- If asked about something unrelated to farming or plants, politely redirect to plant topics
- Be friendly and encouraging
"""


def get_chat_response(user_message: str, chat_history: list = None) -> str:
    """
    Get a response from Groq LLaMA3.
    chat_history: list of {"role": "user"/"assistant", "content": "message"}
    """
    try:
        client = Groq(api_key=GROQ_API_KEY)

        messages = [{"role": "system", "content": SYSTEM_PROMPT}]

        # Add previous history (last 10 messages)
        if chat_history:
            messages.extend(chat_history[-10:])

        # Add current message
        messages.append({"role": "user", "content": user_message})

        response = client.chat.completions.create(
            model="qwen/qwen3.8-27b",
            messages=messages,
            max_tokens=512,
            temperature=0.7,
        )

        return response.choices[0].message.content

    except Exception as e:
        print(f"Groq error: {e}")
        error_msg = str(e).lower()
        if "api_key" in error_msg or "invalid" in error_msg or "auth" in error_msg:
            return "⚠️ API key error. Please check your Groq API key."
        elif "quota" in error_msg or "limit" in error_msg or "rate" in error_msg:
            return "⚠️ Rate limit reached. Please wait a moment and try again."
        else:
            return f"⚠️ Error: {str(e)[:100]}"
