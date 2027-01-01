import csv
import json
import os

import httpx
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

SALES_CSV = r"D:\code_work\python-basics\sales_data.csv"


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


def query_sales(region):
    with open(SALES_CSV, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
        if region != "全部":
            rows = [r for r in rows if r["region"] == region]
        if not rows:
            return {"error": f"没有该地区的数据: {region}"}
        total = sum(int(r["quantity"]) * int(r["price"]) for r in rows)
        count = len(rows)
        return {"region": region, "total": total, "count": count}


def get_weather(city):
    geo = httpx.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": city, "count": 1, "language": "zh"},
        timeout=10,
    ).json()
    results = geo.get("results")
    if not results:
        return {"error": f"找不到城市: {city}"}
    loc = results[0]
    weather = httpx.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": loc["latitude"],
            "longitude": loc["longitude"],
            "current": "temperature_2m,weather_code",
        },
        timeout=10,
    ).json()
    cur = weather["current"]
    return {
        "city": loc["name"],
        "temp": cur["temperature_2m"],
        "weather_code": cur["weather_code"],
    }


TOOLS = [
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
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "查询某个城市今天的天气,返回里的 weather_code 含义：0 晴；1-3 少云/多云/阴；45/48 雾；51-67 雨；71-77 雪；80-82 阵雨；95-99 雷暴",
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
            "name": "query_sales",
            "description": "按地区汇总销售额和条数",
            "parameters": {
                "type": "object",
                "properties": {
                    "region": {
                        "type": "string",
                        "description": "可填 广州/深圳/佛山或全部",
                    }
                },
                "required": ["region"],
            },
        },
    },
]

TOOL_FUNCTIONS = {
    "get_weather": get_weather,
    "calculator": calculator,
    "query_sales": query_sales,
}


def make_client():
    return OpenAI(
        api_key=os.getenv("DEEPSEEK_API_KEY"), base_url="https://api.deepseek.com"
    )


def run_agent(client, messages, max_steps=10):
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
    messages = []
    while True:
        question = input("你: ")
        if question == "exit" or question == "quit":
            break
        messages.append({"role": "user", "content": question})
        reply = run_agent(client, messages)
        print("助手:", reply)
