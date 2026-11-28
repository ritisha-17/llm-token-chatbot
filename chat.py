
from groq import (
    Groq,
    APIConnectionError,
    RateLimitError,
    InternalServerError
)

from dotenv import load_dotenv
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type
)

from datetime import datetime
import csv
import os


# 1. Load API key
load_dotenv()

# 2. Connect to Groq
client = Groq()


# 3. Model and pricing details
MODEL = "openai/gpt-oss-20b"

# Price per 1 million tokens (USD)
INPUT_PRICE = 0.075
OUTPUT_PRICE = 0.30


# 4. CSV file name
LOG_FILE = "cost_log.csv"


# 5. Automatic retry handling
@retry(
    retry=retry_if_exception_type(
        (APIConnectionError, RateLimitError, InternalServerError)
    ),
    stop=stop_after_attempt(3),
    wait=wait_exponential(min=1, max=10),
    reraise=True
)
def create_stream(messages):

    return client.chat.completions.create(
        model=MODEL,
        messages=messages,
        max_tokens=500,
        stream=True
    )


# 6. Store conversation history
messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant. Answer in simple language."
    }
]


# 7. Session usage tracking
session_input_tokens = 0
session_output_tokens = 0
session_total_cost = 0


print("LLM Token Economics Chatbot Started!")
print("Type 'exit' to stop.\n")


# 8. Main chatbot loop
while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":

        print("\n========== SESSION SUMMARY ==========")
        print("Total Input Tokens:", session_input_tokens)
        print("Total Output Tokens:", session_output_tokens)
        print(
            "Total Tokens:",
            session_input_tokens + session_output_tokens
        )
        print(f"Total Estimated Cost: ${session_total_cost:.8f}")
        print("=====================================")

        print("Chatbot ended.")
        break

    # Add user message
    messages.append({
        "role": "user",
        "content": user_input
    })

    assistant_reply = ""
    usage = None

    try:

        # 9. Send request with automatic retry
        stream = create_stream(messages)

        print("AI: ", end="", flush=True)

        # 10. Receive streaming response
        for chunk in stream:

            # Capture token usage
            if chunk.x_groq and chunk.x_groq.usage:
                usage = chunk.x_groq.usage

            # Display AI response
            if chunk.choices:

                content = chunk.choices[0].delta.content

                if content:
                    print(content, end="", flush=True)
                    assistant_reply += content

        print()

        # 11. Save AI response in history
        messages.append({
            "role": "assistant",
            "content": assistant_reply
        })

        # 12. Calculate token usage and cost
        if usage:

            input_tokens = usage.prompt_tokens
            output_tokens = usage.completion_tokens
            total_tokens = usage.total_tokens

            input_cost = (
                input_tokens / 1_000_000
            ) * INPUT_PRICE

            output_cost = (
                output_tokens / 1_000_000
            ) * OUTPUT_PRICE

            total_cost = input_cost + output_cost

            # Update session totals
            session_input_tokens += input_tokens
            session_output_tokens += output_tokens
            session_total_cost += total_cost

            # Display token usage
            print("\nToken Usage:")
            print("Input tokens:", input_tokens)
            print("Output tokens:", output_tokens)
            print("Total tokens:", total_tokens)

            # Display estimated cost
            print("\nEstimated API Cost:")
            print(f"Input cost: ${input_cost:.8f}")
            print(f"Output cost: ${output_cost:.8f}")
            print(f"Total cost: ${total_cost:.8f}")

            # 13. Save details in CSV
            file_exists = os.path.isfile(LOG_FILE)

            with open(
                LOG_FILE,
                "a",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.writer(file)

                # Write headings if file is new
                if not file_exists:
                    writer.writerow([
                        "Timestamp",
                        "Model",
                        "Input Tokens",
                        "Output Tokens",
                        "Total Tokens",
                        "Input Cost USD",
                        "Output Cost USD",
                        "Total Cost USD"
                    ])

                # Write API call details
                writer.writerow([
                    datetime.now().isoformat(timespec="seconds"),
                    MODEL,
                    input_tokens,
                    output_tokens,
                    total_tokens,
                    input_cost,
                    output_cost,
                    total_cost
                ])

            print("\nCost details saved to:", LOG_FILE)

        else:
            print("\nToken usage unavailable. Cost not calculated.")

        print()

    except Exception as e:

        print("\nError:", e)

        # Remove failed user message
        messages.pop()
