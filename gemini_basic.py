import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model="gemini-3.5-flash-lite",  # 기존 gemini-2.5-flash에서 변경
    messages=[
        {"role": "system", "content": "너는 친절하고 유능한 AI 어시스턴트야."},
        {"role": "user", "content": "파이썬으로 제미나이 API 첫 테스트에 성공했어! 축하 인사 한마디 해줘."}
    ]
)

print(response.choices[0].message.content)
