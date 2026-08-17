import os
from dotenv import load_dotenv

def get_api_key() -> str:

    load_dotenv('.env')
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError('Key not found')
    return api_key