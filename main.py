import asyncio
import aiohttp
import os

from downloader import worker


async def main():

    os.makedirs("downloads", exist_ok=True)

    urls = urls = [
    (
        "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf",
        "file1.pdf"
    ),
    (
        "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf",
        "file2.pdf"
    ),
    (
        "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf",
        "file3.pdf"
    ),
    (
        "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf",
        "file4.pdf"
    ),
    (
        "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf",
        "file5.pdf"
    ),
]

    queue = asyncio.Queue()

    for url, filename in urls:
        await queue.put((url, filename))

    async with aiohttp.ClientSession() as session:

        workers = [
            asyncio.create_task(
                worker(queue, session)
            )
            for _ in range(3)
        ]

        await queue.join()

        for task in workers:
            task.cancel()

        await asyncio.gather(
            *workers,
            return_exceptions=True
        )


asyncio.run(main())