from typing import Any, Dict
from langchain_core.runnables import RunnableLambda
from src.config import Config


def smart_middleware():
    """
    Production-style middleware:
    - Works with both agent input (dict with messages)
    - Works with structured output input (plain string)
    - Logs / blocks unsafe prompts
    """

    def process_input(x: Any):
        # Case 1: Agent flow → dict with messages
        if isinstance(x, dict):
            messages = x.get("messages", [])
            if messages and Config.ENABLE_SAFETY_CHECK:
                last_msg = messages[-1]
                user_text = getattr(last_msg, "content", "").lower()

                for word in Config.BLOCKED_KEYWORDS:
                    if word in user_text:
                        raise ValueError("Blocked by middleware: unsafe request detected.")

            return x

        # Case 2: Structured output flow → plain text
        if isinstance(x, str):
            if Config.ENABLE_SAFETY_CHECK:
                text = x.lower()
                for word in Config.BLOCKED_KEYWORDS:
                    if word in text:
                        raise ValueError("Blocked by middleware: unsafe request detected.")
            return x

        # Fallback: pass through unchanged
        return x

    def process_output(x: Any):
        # Can be extended later (logging, analytics, etc.)
        return x

    return RunnableLambda(process_input) | RunnableLambda(process_output)
