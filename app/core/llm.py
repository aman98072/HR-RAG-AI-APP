from groq import Groq
from dotenv import load_dotenv
from app.config.contants import MODEL_NAME, MAX_TOKENS, TEMPERATURE

load_dotenv()
client = Groq()

def llmResponse(messages, model = MODEL_NAME, temperature = TEMPERATURE, max_tokens = MAX_TOKENS):
    result = client.chat.completions.create(
        messages = messages,
        model = model,
        temperature = temperature,
        max_tokens = max_tokens
    )

    return result.choices[0].message.content
    