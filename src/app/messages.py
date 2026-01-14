from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage,
    ToolMessage,
)

def build_system_message():
    return SystemMessage(content=(
        "You are a helpful AI assistant. "
        "You must always answer the user's question clearly and directly. "
        "Do not repeat generic phrases like 'How can I help you?'."
    ))

def build_human_message(user_input: str):
    return HumanMessage(content=user_input)

def build_ai_message(ai_response: str):
    return AIMessage(content=ai_response)

def build_tool_message(tool_name: str, tool_input: str):
    return ToolMessage(tool_name=tool_name, content=tool_input)