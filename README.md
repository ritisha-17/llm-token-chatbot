
# LLM Token Economics Chatbot

## Project Overview
A streaming CLI chatbot built using the Groq API and Python. It generates AI responses in real time, tracks token usage, calculates estimated API costs, and stores usage details in a CSV file.

## Features
- LLM API integration using Groq.
- Real-time streaming responses.
- Conversation history.
- Input and output token tracking.
- Estimated API cost calculation.
- Automatic retry handling for temporary API errors.
- CSV logging of token usage and cost.
- Session-wise token and cost summary.

## Technologies Used
- Python
- Groq API
- LLM (openai/gpt-oss-20b)
- python-dotenv
- Tenacity
- CSV

## Project Structure

```text
llm-token-chatbot/
│
├── chat.py
├── hello.py
├── .env
├── .gitignore
├── cost_log.csv
├── README.md
└── venv/
```

## Setup and Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install the required packages:

```bash
pip install groq python-dotenv tenacity
```

4. Create a `.env` file and add your Groq API key:

```text
GROQ_API_KEY=your_api_key
```

5. Run the chatbot:

```bash
python chat.py
```

## Token Economics

The chatbot records:
- Input tokens
- Output tokens
- Total tokens
- Estimated input cost
- Estimated output cost
- Total estimated cost

Usage details are stored in `cost_log.csv`.

## Learning Outcomes
- Understanding LLM APIs and API keys.
- Implementing streaming AI responses.
- Understanding input and output tokens.
- Calculating estimated API costs.
- Handling API errors using retries.
- Logging API usage using CSV files.
## Project Status
Project successfully implemented and uploaded to GitHub.