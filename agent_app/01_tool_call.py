import json
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def get_weather(city):
    return {"city": city, "weather": "晴", "temp": 25}


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "查询某个城市今天的天气",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "城市名，例如 广州"}
                },
                "required": ["city"],
            },
        },
    }
]


def make_client():
    return OpenAI(
        api_key=os.getenv("DEEPSEEK_API_KEY"), base_url="https://api.deepseek.com"
    )


def main():
    client = make_client()

    messages = [{"role": "user", "content": "广州今天天气怎么样？"}]
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages,
        tools=TOOLS,
    )
    message = response.choices[0].message
    print(message)

    tool_call = message.tool_calls[0]
    arguments = tool_call.function.arguments
    args = json.loads(arguments)
    result = get_weather(**args)
    print(result)

    messages.append(message)
    messages.append(
        {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": json.dumps(result, ensure_ascii=False),
        }
    )
    response = client.chat.completions.create(
        model="deepseek-chat", messages=messages, tools=TOOLS
    )
    print(response.choices[0].message.content)

    response3 = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": "你好"}],
        tools=TOOLS,
    )
    msg = response3.choices[0].message
    print(msg.tool_calls)
    print(msg.content)


if __name__ == "__main__":
    main()
