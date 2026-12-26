# agent의 collector.py 확인용 
from dotenv import load_dotenv
load_dotenv()

import os
import logging
import asyncio

from config import Config
from state import NewsState

logging.basicConfig(
    level=logging.WARNING, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


async def test():
    from langchain_openai import ChatOpenAI
    state = NewsState()
    llm = ChatOpenAI(temperature=0.1, model=Config.MODEL_NAME)

    from agents.collector import RSSCollectorAgent
    agent = RSSCollectorAgent()
    await agent.collect_rss(state)
    print('🟠collect_rss() 후', len(state.raw_news), '개 뉴스 수집')
    print("\n".join([f"{news['title']}-{news['source']}-{news['published_kst']}" for news in state.raw_news[:5]]))

if __name__ == "__main__":
    asyncio.run(test())

    


    