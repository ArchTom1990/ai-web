from typing import List, Dict, Generator
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, AIMessage, SystemMessage
from constants.configuration import SYS_API_KEY


class QwenLLMClient:

    def __init__(
        self,
        api_key: str = SYS_API_KEY,
        base_url: str = "https://dashscope.aliyuncs.com/compatible-mode/v1",
        model: str = "qwen3-max"
    ):
        self.llm = ChatOpenAI(
            api_key=api_key,
            base_url=base_url,
            model=model,
            streaming=True
        )

    def stream_chat(
        self,
        messages: List[Dict[str, str]]
    ) -> Generator[str, None, None]:
        """
        LangChain 流式输出（SSE / Web 用）
        """
        lc_messages = self._convert_messages(messages)

        for chunk in self.llm.stream(lc_messages):
            if chunk.content:
                yield chunk.content

    def _convert_messages(self, messages: List[Dict[str, str]]):
        """
        OpenAI message -> LangChain message
        """
        result = []
        for m in messages:
            role = m["role"]
            content = m["content"]

            if role == "system":
                result.append(SystemMessage(content=content))
            elif role == "assistant":
                result.append(AIMessage(content=content))
            else:
                result.append(HumanMessage(content=content))

        return result
