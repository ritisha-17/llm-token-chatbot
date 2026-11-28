
from groq import Groq
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()

# Connect to Groq
client = Groq()

# Send a message to the AI model
message = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": "Hello! Introduce yourself in one sentence."
        }
    ],
    max_tokens=100
)

# Display AI response
print("Groq:", message.choices[0].message.content)

# Display token usage
print("Input tokens:", message.usage.prompt_tokens)
print("Output tokens:", message.usage.completion_tokens)
