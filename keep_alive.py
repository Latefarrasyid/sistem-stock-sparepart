"""Membuka aplikasi Streamlit seperti pengunjung biasa agar tidak 'tidur'.
Dijalankan otomatis oleh GitHub Actions (lihat .github/workflows/keep_alive.yml)."""
import asyncio
import os

from playwright.async_api import async_playwright

URL = os.getenv("APP_URL", "https://aplikasi-stock-maestro.streamlit.app")


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto(URL, wait_until="domcontentloaded", timeout=120_000)
        await page.wait_for_timeout(8_000)

        wake = page.get_by_role("button", name="Yes, get this app back up!")
        if await wake.count() > 0:
            print("Aplikasi sedang tidur -> menekan tombol bangunkan ...")
            await wake.click()
            await page.wait_for_timeout(90_000)  # tunggu aplikasi selesai start
        else:
            print("Aplikasi sudah aktif.")
            await page.wait_for_timeout(20_000)  # tetap 'berkunjung' agar terhitung aktif
        await browser.close()


asyncio.run(main())
