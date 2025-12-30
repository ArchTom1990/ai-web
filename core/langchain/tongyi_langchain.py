from langchain_community.chat_models import ChatTongyi
from langchain_core.messages import HumanMessage, SystemMessage
from langchain.memory import ConversationBufferMemory
from constants.configuration import SYS_API_KEY

# 大模型，我这个调用，是有很多不同用户从前台调用的，这里的memory 是不是有bug

class TongyiChatSession:

    def __init__(
        self,
        system_prompt: str,
        model: str = "qwen3-max",
        temperature: float = 0.7,
        max_tokens: int = 512
    ):
        self.llm = ChatTongyi(
            model=model,
            dashscope_api_key=SYS_API_KEY,
            temperature=temperature,
            max_tokens=max_tokens
        )

        # ✅ LangChain Memory
        self.memory = ConversationBufferMemory(
            return_messages=True
        )

        # 初始化 system prompt
        self.memory.chat_memory.add_message(
            SystemMessage(content=system_prompt)
        )

    def chat(self, prompt: str, **kwargs) -> str:
        content = prompt.format(**kwargs)

        # 1. 取历史消息
        messages = self.memory.chat_memory.messages

        # 2. 加入用户消息
        messages.append(HumanMessage(content=content))

        # 3. 调用模型
        response = self.llm.invoke(messages)

        # 4. 存入 memory
        self.memory.chat_memory.add_message(response)

        return response.content
