from pydantic import BaseModel, Field
from typing import List
from src.app.models import get_model
from src.app.middleware import smart_middleware


class PersonProfile(BaseModel):
    name: str = Field(..., description="The full name of the person")
    age: int = Field(..., description="The age of the person in years")
    skills: List[str] = Field(..., description="A list of skills the person possesses")

def extract_profile(text: str):
    """
    Uses structured output with LLM (as per structuredoutput.ipynb)
    """

    model = get_model("groq")
    # 👇 This is the key LangChain feature
    structured_llm = model.with_structured_output(PersonProfile)
    # 👇 Apply middleware after structured output
    structured_with_middleware = smart_middleware() | structured_llm
    result = structured_with_middleware.invoke(text)
    return result