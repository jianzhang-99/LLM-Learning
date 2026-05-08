from langchain_openai import ChatOpenAI

model= ChatOpenAI(
    model="Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf",
    base_url="http://124.71.155.113:8080/v1",
    api_key="not-needed",
    temperature=0.7,
)