from .call_func  import call_function
from openai.types.chat import ChatCompletion

def print_response(response: ChatCompletion, user_prompt: str, verbose: bool = False) -> None:

    if verbose:
        print(f'User prompt: {user_prompt}')
        print('Prompt tokens: ',response.usage.prompt_tokens)
        print('Response tokens: ', response.usage.completion_tokens)

    tool_calls = response.choices[0].message.tool_calls

    if tool_calls:
        for tool_call in tool_calls:
                result_message = call_function(tool_call, verbose)
                print(f"-> {result_message['content']}")

    print(response.choices[0].message.content)

    