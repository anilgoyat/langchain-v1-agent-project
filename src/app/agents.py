from langchain.agents import create_agent
from src.app.models import get_model
from src.app.tools import get_tools


def build_agent(memory=None):
    model = get_model("google")   # Force Gemini because it works reliably
    tools = get_tools()

    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt=(
            "You are a helpful assistant. "
            "Always use tools for math, weather, and time questions."
        )
    )

    return agent
