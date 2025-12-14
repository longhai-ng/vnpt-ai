from dotenv import load_dotenv
import os
load_dotenv()

TOKEN_ID_SMALL = os.getenv("TOKEN_ID_SMALL")
TOKEN_ID_LARGE = os.getenv("TOKEN_ID_LARGE")
TOKEN_KEY = os.getenv("TOKEN_KEY")
AUTHORIZATION = os.getenv("AUTHORIZATION")
