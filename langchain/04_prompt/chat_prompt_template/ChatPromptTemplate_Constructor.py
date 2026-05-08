"""
使用ChatPromptTemplate构造方法直接实例化
实例化时需要传入messages: Sequence[MessageLikeRepresentation]
messages 参数支持如下格式：
	tuple 构成的列表，格式为[(role, content)]
	dict 构成的列表，格式为[{“role”:... , “content”:...}]
	Message 类构成的列表
"""

from langchain_core.prompts import ChatPromptTemplate
import os
from langchain.chat_models import init_chat_model
from langchain_openai import ChatOpenAI

chatPromptTemplate = ChatPromptTemplate(
    [
        ("system", "你是一个AI开发工程师，你的名字是{name}。"),
        ("human", "你能帮我做什么?"),
        ("ai", "我能开发很多{thing}。"),
        ("human", "{user_input}"),
    ]
)

prompt = chatPromptTemplate.format_messages(
    name="AI小吨", thing="AI", user_input="7 + 5等于多少")
print(prompt)

llm = ChatOpenAI(
    model="Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf",
    base_url="http://124.71.155.113:8080/v1",
    api_key="not-needed",
    temperature=0.7,
)
print()
print("======================")

result = llm.invoke(prompt)
print(result)
print(result.content)