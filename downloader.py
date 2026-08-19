import aiohttp
import asyncio
import os


DOWNLOAD_FOLDER = "downloads"


async def download_file(session, url, filename):

    print(f"Downloading: {filename}")

    async with session.get(url) as response:

        response.raise_for_status()

        file_path = os.path.join(
            DOWNLOAD_FOLDER,
            filename
        )

        with open(file_path, "wb") as file:

            while True:

                chunk = await response.content.read(8192)

                if not chunk:
                    break

                file.write(chunk)

    print(f"Completed: {filename}")


async def worker(queue, session):

    while True:

        url, filename = await queue.get()

        try:

            await download_file(
                session,
                url,
                filename
            )

        except Exception as error:

            print(
                f"Error downloading {filename}: {error}"
            )

        finally:

            queue.task_done()