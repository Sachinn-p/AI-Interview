

import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

# Load API Key and Models from environment
GROQ_API_KEY = os.getenv("DEFAULT_GROQ_API_KEY")
LLM_MODEL = os.getenv("GROQ_LLM_MODEL", "meta-llama/llama-4-scout-17b-16e-instruct")
CODE_LLM_MODEL = os.getenv("GROQ_CODE_LLM_MODEL", "qwen/qwen3-32b")

# Initialize LLM instances
llm = ChatGroq(groq_api_key=GROQ_API_KEY, model=LLM_MODEL)
code_llm = ChatGroq(groq_api_key=GROQ_API_KEY, model=CODE_LLM_MODEL)
