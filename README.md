🚀 LangChain v1 Agent Project

A production-style GenAI application built with LangChain v1, demonstrating real-world patterns such as agents, tools, middleware, memory, configuration management, and structured output extraction.

This project is designed as a serious learning + portfolio project that reflects how modern LLM systems are architected in practice.

✨ What this project demonstrates

This is not just a chatbot.
It showcases how to build a modular GenAI system with:

LLM abstraction (multiple providers)

Agent orchestration

Tool usage

Middleware / guardrails

Memory strategies

Structured extraction

Config-driven behavior

The focus is on architecture clarity and engineering design, not hype.

🧠 Features
🤖 Core Capabilities

LangChain v1 Agent Loop

Multi-turn conversations

Tool-aware agent behavior

Multi-LLM Support

Groq (Llama 3.1)

Google Gemini

Easily switchable via configuration

Two Modes

Mode 1: Structured profile extraction

Mode 2: Chat with agent (with memory + tools)

🛠️ Tools Available

The agent can access modular tools such as:

Weather lookup

Calculator (add, multiply, divide)

Current time

Tool discovery (list available tools)

⚠️ Tool reliability depends on the underlying model behavior.
Gemini generally performs better than Groq for tool usage.

🛡️ Middleware & Guardrails

Input validation layer

Configurable blocked keywords

Middleware pipeline for:

Safety checks

Logging hooks

Future extensibility

If unsafe keywords are detected, the request is blocked gracefully.

💾 Memory & Context Management

Custom memory module with three strategies:

Strategy	Behavior
buffer	Keeps last N messages
summary	Keeps first + last messages
entity	Keeps only important messages

Runtime commands:

memory → inspect memory state

clear → reset conversation

📊 Structured Output (Pydantic)

Implements deterministic structured extraction using:

with_structured_output()

Pydantic models for schema validation

Example:

Input:

Rahul is 26 years old and knows Python, React and Docker


Output:

{
  "name": "Rahul",
  "age": 26,
  "skills": ["Python", "React", "Docker"]
}

⚙️ Configuration System

All behavior is driven via:

.env

src/config.py

You can control:

Model provider

Memory strategy

Safety checks

Tool enablement

System prompts

Most behavior changes require no code edits.

📂 Project Structure
src/
  app/
    agents.py        # Agent construction
    models.py        # LLM factory (Groq / Gemini)
    tools.py         # Tool definitions
    middleware.py    # Guardrails & interception
    structured.py    # Pydantic structured extraction
  memory.py         # Custom memory strategies
  config.py         # Central configuration
main.py             # Entry point


Clean, modular, and extensible.

⚙️ Installation & Setup
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py


Make sure you have a .env file:

GOOGLE_API_KEY=your_key_here
GROQ_API_KEY=your_key_here

▶️ Usage

When you run:

python main.py


You get two modes:

Mode 1: Structured Extraction
Enter choice: 1
Enter text: Rahul is 26 and knows Python, React


→ Returns structured JSON.

Mode 2: Chat with Agent
Enter choice: 2
You: What is the weather in Delhi?
You: Add 5 and 7
You: What is LangChain?
You: memory
You: clear


Supports:

Multi-turn conversation

Memory tracking

Tool usage

Guardrails

🧪 Example Prompts to Try
add 10 and 20
multiply 4 and 8
what is weather in London
what time is it
what is generative ai
memory
clear

🧰 Tech Stack

Python 3.10+

LangChain v1

Groq API

Google Gemini API

Pydantic v2

python-dotenv

📌 Project Status

Status: Stable portfolio-grade prototype

This project demonstrates:

Real GenAI architecture patterns

Modular design

Config-driven behavior

Agent/tool/memory orchestration

It is suitable for:

Interviews

GitHub portfolio

Learning LangChain deeply

Extending into production with infrastructure (rate limiting, queues, caching, monitoring)

⚠️ Honest Note on LLM Providers

Tool reliability and agent behavior depend on the underlying model:

Gemini → more reliable for tools

Groq → very fast but less consistent for tool calling

Free-tier quotas may occasionally trigger 429 RESOURCE_EXHAUSTED

This reflects real-world GenAI engineering constraints and is intentionally visible in this project.
