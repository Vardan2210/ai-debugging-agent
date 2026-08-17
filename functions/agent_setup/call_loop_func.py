from .response_func import get_response
from .call_func import call_function
from openai import OpenAI
import sys

def call_loop(client: OpenAI, messages=list[dict[str,str]], verbose: bool = False) -> None:

    message_copy = messages.copy()
    for _ in range(20):
        response = get_response(client, messages)
        message = response.choices[0].message
        message_copy.append(message)

        tool_calls = response.choices[0].message.tool_calls

        if tool_calls:
            for tool_call in tool_calls:
                result_message = call_function(tool_call, verbose)
                messages.append(result_message)
        else:
            return message.content
    print('Error: tool call limit exceeded')
    sys.exit(1)
