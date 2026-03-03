import asyncio

from pyppeteer import launch


async def main():
    browser = await launch(headers=False)
    page = await browser.newPage()
    await page.goto('https://www.baidu.com')

if __name__ == '__main__':
    asyncio.get_event_loop().run_until_complete(main())

