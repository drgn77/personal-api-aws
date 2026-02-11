import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "Personal API on AWS")
APP_VERSION = os.getenv("APP_VERSION", "0.1.0")
AUTHOR = os.getenv("AUTHOR", "unknown")
