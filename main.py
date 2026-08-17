from functions import (
    get_api_key, 
    get_args, 
    ai_client, 
    call_loop
)
from configs.prompts import system_prompt

def main():
    api_key = get_api_key()
    args = get_args()
    client = ai_client(api_key)

    messages= [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    print(call_loop(client, messages, args.verbose))

if __name__ == '__main__':
    main()