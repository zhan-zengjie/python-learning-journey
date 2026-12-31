import json
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def get_weather(city):
    data = {
        "广州": {"weather": "晴", "temp": 25},
        "北京": {"weather": "多云", "temp": 12},
    }
    result = data.get(city, {"weather": "未知", "temp": None})
    result["city"] = city
    return result


def calculator(a, b, op):
    if op == "+":
        return {"result": a + b}
    elif op == "-":
        return {"result": a - b}
    elif op == "*":
        return {"result": a * b}
    elif op == "/":
        if b == 0:
            return {"error": "除数不能为0"}
        return {"result": a / b}
    else:
        return {"error": f"不支持的运算符: {op}"}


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
    },
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "进行四则运算",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "第一个数"},
                    "b": {"type": "number", "description": "第二个数"},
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


def make_client():
    return OpenAI(
        api_key=os.getenv("DEEPSEEK_API_KEY"), base_url="https://api.deepseek.com"
    )


def run_agent(client, question, max_steps=10):
    messages = [{"role": "user", "content": question}]
    step = 0
    while step < max_steps:
        step += 1
        response = client.chat.completions.create(
            model="deepseek-chat", messages=messages, tools=TOOLS
        )
        message = response.choices[0].message
        messages.append(message)
        if not message.tool_calls:
            return message.content
        for tool_call in message.tool_calls:
            name = tool_call.function.name
            args = json.loads(tool_call.function.arguments)
            print("  [调工具]", name, args)
            func = TOOL_FUNCTIONS[name]
            result = func(**args)
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(result, ensure_ascii=False),
                }
            )
    return "超过最大轮数"


if __name__ == "__main__":
    client = make_client()
    for q in [
        "广州今天天气怎么样？",
        "广州和北京今天天气怎么样？",
        "用计算器算一下 123 * 456",
        "你好",
    ]:
        print("问：", q)
        print("答：", run_agent(client, q))
