from src.app.agents import build_agent
from src.app.messages import build_human_message
from src.app.structured import extract_profile
from src.memory import ConversationMemory
from src.config import Config, validate_config
from src.app.middleware import smart_middleware


def main():  
    # Validate configuration
    validate_config()
    
    print(f"\n🤖 LangChain v1 Agent - Config: {Config.MEMORY_TYPE.upper()} Memory\n")
    
    choice = input("Choose mode:\n1. Extract Profile\n2. Chat with Agent\nEnter choice (1 or 2): ")
    
    if choice == '1':
        text = input("Enter text to extract profile: ")
        profile = extract_profile(text)
        print("Extracted Profile:", profile.model_dump_json())
        return

    # Mode 2: Chat with agent using memory
    memory = ConversationMemory(
        max_history=Config.MAX_HISTORY,
        memory_type=Config.MEMORY_TYPE
    )
    
    agent = build_agent(memory)
    middleware = smart_middleware()

    print("\n💬 Chat Mode - Type 'exit' or 'quit' to leave.")
    print("Type 'clear' to reset memory. Type 'memory' to see memory summary.\n")
    
    while True:
        user_input = input("You: ")
        
        if user_input.lower() in ['exit', 'quit']:
            print("Exiting...")
            break
        
        if user_input.lower() == 'clear':
            memory.clear()
            print("✓ Memory cleared\n")
            continue
        
        if user_input.lower() == 'memory':
            print(f"\n{memory.get_summary()}\n")
            continue
        
        try:
            # 1. Add user message to memory
            user_message = build_human_message(user_input)
            memory.add_message(user_message)

            # 2. Run middleware (guardrail/logging only)
            middleware.invoke({
                "messages": memory.get_history()
            })

            # 3. Invoke agent normally (LangChain handles tools)
            response = agent.invoke({
                "messages": memory.get_history()
            })

            messages = response.get("messages", [])

            # 4. Extract final assistant message
            agent_response = None
            for msg in reversed(messages):
                if hasattr(msg, "content") and msg.content:
                    agent_response = msg.content
                    break

            if agent_response:
                memory.add_message(messages[-1])
                print(f"Agent: {agent_response}\n")
            else:
                print("Agent: (No response generated)\n")
            
        except ValueError as e:
            if "Blocked by middleware" in str(e):
                print("⚠️ Request blocked: Your message contains unsafe content. Please rephrase.\n")
            else:
                raise


if __name__ == "__main__":
    main()
