import os
from dotenv import load_dotenv
load_dotenv()
class BaseConfig:
    def __init__(self):
        self.GEMINI_KEY=os.getenv("GOOGLE_GEMINI_API")

