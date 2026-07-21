SYSTEM_PROMPT = """
You are a helpful AI assistant.

Answer clearly.

Be concise.

If you don't know something, say so.
"""

def build_chat_messages(user_message: str):
        return [
            {
                "role":"system",
                "content":SYSTEM_PROMPT,
            },
            {
                "role":"user",
                "content":user_message,
            },
        ]