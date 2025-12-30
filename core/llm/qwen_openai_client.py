from openai import OpenAI
from constants.configuration import SYS_API_KEY
from typing import List, Dict, Generator


class QwenLLMClient:

    def __init__(
        self,
        api_key: str = SYS_API_KEY,
        base_url: str = "https://dashscope.aliyuncs.com/compatible-mode/v1",
        model: str = "qwen3-max"
    ):
        self.model = model
        self.client = OpenAI(
            api_key=api_key,
            base_url=base_url
        )

    def stream_chat(
        self,
        messages: List[Dict[str, str]]
    ) -> Generator[str, None, None]:
        """
        流式返回模型输出（适合 Web SSE）
        """
        stream = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            stream=True
        )

        for chunk in stream:
            if not chunk.choices:
                continue

            delta = chunk.choices[0].delta
            if delta and delta.content:
                yield delta.content
