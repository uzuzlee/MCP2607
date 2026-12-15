import os
import time

from dotenv import load_dotenv

# .env 파일 불러오기
print(load_dotenv())

# 현재 파일명과 실행 시간 출력
print(f"{os.path.basename(__file__)} 실행됨 {time.strftime('%Y-%m-%d %H:%M:%S')}")

# OPENAI_API_KEY 출력
print(f'\tOPENAI_API_KEY={os.getenv("OPENAI_API_KEY")[:20]}...')