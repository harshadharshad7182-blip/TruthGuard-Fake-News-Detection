from groq import Groq
from dotenv import load_dotenv
from pathlib import Path
import os


# Locate the project root .env file
env_path = Path(__file__).resolve().parents[3] / ".env"

# Load environment variables
load_dotenv(env_path)

# Read Groq API key
api_key = os.getenv("GROQ_API_KEY")

# Create Groq client
client = Groq(api_key=api_key)