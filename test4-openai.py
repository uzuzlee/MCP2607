import os
from dotenv import load_dotenv

load_dotenv(override=True)

key = os.getenv("OPENAI_API_KEY")

print("키 존재:", key is not None)
print("키 시작:", key[:7] if key else None)
print("키 길이:", len(key) if key else 0)

import os
from dotenv import load_dotenv

load_dotenv()

from openai import OpenAI

client = OpenAI()  # 환경변수에서 API Key 자동으로 불러오기

responses = client.responses.create(
    model="gpt-4o",
    input="OpenAI를 한 문장으로 설명해줘"
)

print('yeah', responses.output_text)
