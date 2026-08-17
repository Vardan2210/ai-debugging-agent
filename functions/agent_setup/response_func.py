from openai import OpenAI
from configs.tools import available_functions
from openai.types.chat import ChatCompletion

def get_response(client: OpenAI, messages=list[dict[str,str]]) -> ChatCompletion:

    response = client.chat.completions.create(
        model='openrouter/free', 
        messages=messages, 
        temperature=0,
        tools=available_functions,
        )

    if response.usage is None:
        raise RuntimeError('failed to connect with the api')

    return response
