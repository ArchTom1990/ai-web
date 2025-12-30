from openai import OpenAI
from constants.configuration import SYS_API_KEY

# 宝宝，我要这个改成class，同时 可以动态传输message， 返回的流式。 我要做成web 返回的形式

client = OpenAI(
    api_key=SYS_API_KEY,
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)


stream = client.chat.completions.create(
    model="qwen3-max",
    messages=[
        {"role": "user", "content": "你是谁？"}
    ],
    stream=True
)

for chunk in stream:
    if chunk.choices and chunk.choices[0].delta:
        # content = chunk.choices[0].delta.get("content")
        choice = chunk.choices[0]
        if choice.delta is not None and choice.delta.content is not None:
            print(choice.delta.content, end="", flush=True)
