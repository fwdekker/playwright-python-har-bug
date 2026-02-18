from asyncio import run, Event

from playwright.async_api import async_playwright


async def async_main():
    async with async_playwright() as playwright:
        context = await playwright["chromium"].launch_persistent_context("out/profile",
                                                                        headless=False,
                                                                        record_har_path="out/recording.har")

        event = Event()
        async def on_exit(_):
            print("Manual close detected. Triggering event.")
            event.set()
        context.on("close", on_exit)

        page = context.pages[0]
        await page.goto("https://example.org/")

        print("Awaiting event trigger.")
        await event.wait()
        print("Awaiting context close.")
        await context.close()


if __name__ == "__main__":
    run(async_main())
