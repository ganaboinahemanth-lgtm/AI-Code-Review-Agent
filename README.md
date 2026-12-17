# AI Code Review Agent

An AI-powered code review assistant that analyzes code, identifies bugs, suggests corrections, and learns developer preferences using persistent memory.

## Features

- AI-powered code reviews using Groq.
- Supports Python and JavaScript.
- Identifies logical errors and code quality issues.
- Provides beginner-friendly explanations and corrected code.
- Uses Hindsight to recall previous coding preferences.
- Learns from developer feedback for future reviews.

## Technology Stack

- Python
- Streamlit
- Groq API
- Hindsight Cloud
- python-dotenv

## How It Works

1. Developer submits code.
2. Hindsight recalls relevant memories.
3. Groq analyzes the code using the recalled context.
4. The agent provides a review and corrected code.
5. Developer submits feedback.
6. Hindsight stores the feedback for future reviews.

## Installation

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
cd CodeReviewAgent
python -m venv .venv
```

Activate the virtual environment and install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file containing:

```env
GROQ_API_KEY=your_groq_api_key
HINDSIGHT_API_KEY=your_hindsight_api_key
HINDSIGHT_BASE_URL=https://api.hindsight.ai
```

Run the application:

```bash
python -m streamlit run app.py
```

## Project Purpose

To demonstrate how AI agents can use persistent memory to learn from past interactions and provide increasingly relevant code reviews.

## Built For

Hack With Hyderabad 4.0

**Theme:** AI Agents That Learn Using Hindsight