"""
Memory management for conversation history
Supports multiple memory types: buffer, summary, entity
"""
from typing import List, Dict, Any
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from src.config import Config


class ConversationMemory:
    """Manages conversation history with configurable strategies"""
    
    def __init__(self, max_history: int = None, memory_type: str = "buffer"):
        """
        Initialize memory
        
        Args:
            max_history: Max number of turns to keep (default from config)
            memory_type: Type of memory - 'buffer' (all), 'summary' (summarized), 'entity' (key info)
        """
        self.max_history = max_history or Config.MAX_HISTORY
        self.memory_type = memory_type or Config.MEMORY_TYPE
        self.history: List[BaseMessage] = []
        self.metadata = {
            "total_turns": 0,
            "user_queries": 0,
            "ai_responses": 0
        }
    
    def add_message(self, message: BaseMessage) -> None:
        """Add message to history"""
        self.history.append(message)
        
        # Track metadata
        if isinstance(message, HumanMessage):
            self.metadata["user_queries"] += 1
        elif isinstance(message, AIMessage):
            self.metadata["ai_responses"] += 1
        
        # Enforce max history limit
        if len(self.history) > self.max_history:
            self._apply_memory_strategy()
    
    def _apply_memory_strategy(self) -> None:
        """Apply memory reduction strategy based on memory_type"""
        if self.memory_type == "buffer":
            # Keep only recent messages
            self.history = self.history[-self.max_history:]
        elif self.memory_type == "summary":
            # Keep first + last N messages (lose middle)
            if len(self.history) > self.max_history:
                keep_first = self.max_history // 3
                keep_last = self.max_history - keep_first
                self.history = self.history[:keep_first] + self.history[-keep_last:]
        elif self.memory_type == "entity":
            # Keep only AI responses and critical user messages
            filtered = [m for m in self.history if isinstance(m, AIMessage) or 
                       ("important" in str(m).lower())]
            self.history = filtered[-self.max_history:]
    
    def get_history(self) -> List[BaseMessage]:
        """Get full conversation history"""
        return self.history.copy()
    
    def get_context(self) -> Dict[str, Any]:
        """Get message history and metadata for agent"""
        return {
            "messages": self.get_history(),
            "metadata": self.metadata
        }
    
    def clear(self) -> None:
        """Clear conversation history"""
        self.history = []
        self.metadata = {
            "total_turns": 0,
            "user_queries": 0,
            "ai_responses": 0
        }
    
    def get_summary(self) -> str:
        """Get human-readable conversation summary"""
        return (
            f"Conversation Summary:\n"
            f"- Total turns: {len(self.history)}\n"
            f"- User queries: {self.metadata['user_queries']}\n"
            f"- AI responses: {self.metadata['ai_responses']}\n"
            f"- Memory type: {self.memory_type}\n"
            f"- Max history: {self.max_history}"
        )
