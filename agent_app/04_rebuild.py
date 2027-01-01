import json
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def get_weather(city):
    return {city: "晴"}


def calculator(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            return "除数不能为0"
        return a / b
    else:
        return "请输入有效的op"


client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"), base_url="https://api.deepseek.com"
)

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "查询某个城市的天气",
            "parameters": {
                "type": "object",
                "properties": {"city": {"type": "string", "description": "城市的名称"}},
                "required": ["city"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "对两个数字进行四则运算",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "第一个数字"},
                    "b": {"type": "number", "description": "第二个数字"},
                    "op": {
                        "type": "string",
                        "description": "运算符，只能是 + - * / 之一",
                        "enum": ["+", "-", "*", "/"],
                    },
                },
                "required": ["a", "b", "op"],
            },
        },
    },
]
TOOL_FUNCTIONS = {"get_weather": get_weather, "calculator": calculator}


def run_agent(client, messages):
    step = 0
    while step < 10:
        step += 1
        response = client.chat.completions.create(
            model="deepseek-chat", messages=messages, tools=TOOLS
        )
        message = response.choices[0].message
        if not message.tool_calls:
            return message.content
        messages.append(message)
        for tool_call in message.tool_calls:
            name = tool_call.function.name
            args = json.loads(tool_call.function.arguments)
            result = TOOL_FUNCTIONS[name](**args)
            print("  [调工具]", name, args)
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(result, ensure_ascii=False),
                }
            )
    return "超过最大轮数"


if __name__ == "__main__":
    messages = []
    while True:
        question = input("你: ")
        if question == "exit":
            break
        messages.append({"role": "user", "content": question})
        reply = run_agent(client, messages)
        print("助手:", reply)
