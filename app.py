import os
import json
from openai import OpenAI
from dotenv import load_dotenv

from utils.prompt import SYSTEM_PROMPT
from schemas.tool_schemas import TOOL_SCHEMAS
from utils.executor import execute_tool

load_dotenv()

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.environ["HF_TOKEN"],
)

messages = []


def llm_api(content: str):
    # 1. Append the user message
    messages.append({"role": "user", "content": content})

    # Agentic loop: keep going until the LLM gives a final text response
    while True:
        # 2. Call the LLM — always pass the tool schemas so it knows what tools exist
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b:groq",
            messages=messages,
            tools=TOOL_SCHEMAS,
            tool_choice="auto",  # let the LLM decide whether to call a tool
        )

        assistant_message = response.choices[0].message

        # 3. Check if the LLM wants to call one or more tools
        if assistant_message.tool_calls:
            # Append the assistant's tool-call request to the history
            messages.append(assistant_message)

            # Execute each requested tool and append the results
            for tool_call in assistant_message.tool_calls:
                tool_name = tool_call.function.name
                tool_args = json.loads(tool_call.function.arguments)

                print(f"  [Tool call] {tool_name}({tool_args})")
                tool_result = execute_tool(tool_name, tool_args)

                # 4. Append the tool result — the LLM will read this on the next loop
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,   # must match the request id
                    "content": tool_result,
                })

            # Loop back: send the tool result(s) to the LLM for a final answer

        else:
            # No tool call → this is the LLM's final text answer
            final_answer = assistant_message.content
            messages.append({"role": "assistant", "content": final_answer})
            print(f"\nAI: {final_answer}\n")
            break  # exit the agentic loop


if __name__ == "__main__":
    print("Chat with AI (exit to quit):\n")
    messages.append({"role": "system", "content": SYSTEM_PROMPT})
    while True:
        prompt = input("\nUser: ")
        if prompt == "exit":
            break
        llm_api(prompt)
