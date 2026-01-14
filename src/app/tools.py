"""
Enhanced tools for the LangChain agent - Simplified for reliability with Groq
"""
from langchain.tools import tool
from datetime import datetime


@tool
def get_weather(location: str) -> str:
    """Get the current weather for a location. Takes location name as input."""
    weather_data = {
        "new york": "Sunny, 72°F",
        "london": "Cloudy, 55°F",
        "delhi": "Clear, 68°F",
        "tokyo": "Rainy, 68°F",
        "sydney": "Clear, 75°F",
    }
    location_lower = location.lower().strip()
    if location_lower in weather_data:
        return weather_data[location_lower]
    return f"Sunny, 70°F in {location}"


@tool
def add(a: int, b: int) -> int:
    """Add two numbers together. Returns their sum."""
    result = a + b
    return result


@tool
def multiply(a: float, b: float) -> float:
    """Multiply two numbers. Returns their product."""
    result = a * b
    return result


@tool
def divide(a: float, b: float) -> str:
    """Divide two numbers. Returns result as string to handle errors gracefully."""
    if b == 0:
        return "Error: Cannot divide by zero"
    result = round(a / b, 2)
    return f"{a} / {b} = {result}"


@tool
def get_time() -> str:
    """Get current date and time."""
    now = datetime.now()
    return now.strftime('%Y-%m-%d %H:%M:%S')


def get_tools():
    """Return list of available tools."""
    return [get_weather, add, multiply, divide, get_time]

