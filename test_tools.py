#!/usr/bin/env python3
"""Quick test of agent tool calling"""

from src.app.agents import build_agent
from src.memory import ConversationMemory
from langchain_core.messages import HumanMessage

# Build agent with tools
agent = build_agent()
memory = ConversationMemory()

# Test weather query
print("=" * 60)
print("Testing Weather Tool")
print("=" * 60)

messages = [HumanMessage(content='what is the weather in london?')]
result = agent.invoke({'messages': messages})

print("\nAgent Response:")
print(result)

# Check if tool was called
if result.get('messages'):
    last_msg = result['messages'][-1]
    print(f"\nLast message type: {type(last_msg).__name__}")
    if hasattr(last_msg, 'tool_calls'):
        print(f"Tool calls: {last_msg.tool_calls}")
    if hasattr(last_msg, 'content'):
        print(f"Content: {last_msg.content}")
