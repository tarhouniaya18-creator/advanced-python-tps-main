import asyncio
from crawl4ai import AsyncWebCrawler

async def main():
    async with AsyncWebCrawler(verbose=True) as crawler:
        result = await crawler.arun(url="https://docs.python.org/3/")
        print("Titre :", result.metadata.get("title"))
        print("Contenu (extrait) :", result.markdown[:500])

if __name__ == "__main__":
    asyncio.run(main())