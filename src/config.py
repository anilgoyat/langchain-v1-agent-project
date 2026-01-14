"""
Configuration management for LangChain app
Loads settings from .env and provides defaults
"""
import os
from dotenv import load_dotenv
from typing import List

load_dotenv()


class Config:
    """Application configuration"""
    
    # LLM Settings
    PRIMARY_MODEL = os.getenv("PRIMARY_MODEL", "groq:llama-3.1-8b-instant")
    BACKUP_MODEL = os.getenv("BACKUP_MODEL", "groq:llama-3.1-70b-versatile")
    
    # API Keys
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    
    # Middleware Settings
    BLOCKED_KEYWORDS: List[str] = [
        "hack", "attack", "exploit", "malware", "virus",
        "steal", "fraud", "illegal", "crime", "violence"
    ]
    
    ENABLE_SAFETY_CHECK = os.getenv("ENABLE_SAFETY_CHECK", "true").lower() == "true"
    ENABLE_LOGGING = os.getenv("ENABLE_LOGGING", "true").lower() == "true"
    LOG_FILE = os.getenv("LOG_FILE", "logs/app.log")
    
    # Memory Settings
    MAX_HISTORY = int(os.getenv("MAX_HISTORY", "10"))  # Max conversation turns
    MEMORY_TYPE = os.getenv("MEMORY_TYPE", "buffer")  # buffer, summary, entity
    
    # Tool Settings
    ENABLE_WEATHER_TOOL = os.getenv("ENABLE_WEATHER_TOOL", "true").lower() == "true"
    ENABLE_CALCULATOR_TOOL = os.getenv("ENABLE_CALCULATOR_TOOL", "true").lower() == "true"
    ENABLE_SEARCH_TOOL = os.getenv("ENABLE_SEARCH_TOOL", "true").lower() == "true"
    ENABLE_FILE_TOOL = os.getenv("ENABLE_FILE_TOOL", "true").lower() == "true"
    
    # Search API (for web search tool)
    SEARCH_API_KEY = os.getenv("SEARCH_API_KEY", "")  # Google Custom Search or SerpAPI key
    
    # Structured Output Settings
    ENABLE_STRUCTURED_OUTPUT = os.getenv("ENABLE_STRUCTURED_OUTPUT", "true").lower() == "true"
    
    # Agent Settings
    AGENT_SYSTEM_PROMPT = os.getenv(
        "AGENT_SYSTEM_PROMPT",
        """You are a helpful AI assistant. You have access to tools and you MUST use them.

Available tools:
1. get_weather(location) - Get weather for a location
2. add(a, b) - Add two numbers
3. multiply(a, b) - Multiply two numbers
4. divide(a, b) - Divide two numbers
5. get_time() - Get current time

CRITICAL RULES:
- If user asks about weather, climate, temperature, or location → CALL get_weather tool
- If user asks about math, addition, sum → CALL add tool
- If user asks about time, date, or what time is it → CALL get_time tool
- ALWAYS call appropriate tool first, THEN give answer based on tool result
- Do NOT guess or make up information - ALWAYS use tools when available
- For any question that matches a tool, call that tool immediately"""
    )
    
    @classmethod
    def get_config_summary(cls) -> dict:
        """Return current configuration as dict"""
        return {
            "primary_model": cls.PRIMARY_MODEL,
            "safety_check_enabled": cls.ENABLE_SAFETY_CHECK,
            "logging_enabled": cls.ENABLE_LOGGING,
            "max_history": cls.MAX_HISTORY,
            "memory_type": cls.MEMORY_TYPE,
            "tools_enabled": {
                "weather": cls.ENABLE_WEATHER_TOOL,
                "calculator": cls.ENABLE_CALCULATOR_TOOL,
                "search": cls.ENABLE_SEARCH_TOOL,
                "file": cls.ENABLE_FILE_TOOL,
            }
        }


def validate_config() -> bool:
    """Validate that required API keys are set"""
    if not Config.GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY environment variable not set")
    return True
