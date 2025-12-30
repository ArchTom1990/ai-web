from tongyi_langchain import TongyiChatSession

session = TongyiChatSession(
    system_prompt="你是一个专业的电商客服助手"
)

print(session.chat("这件{product}质量怎么样？", product="羽绒服"))
print(session.chat("适合什么季节穿？"))
print(session.chat("有优惠吗？"))

