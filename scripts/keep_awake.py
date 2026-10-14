"""Check the deployed dashboard in Chromium, waking it when necessary.

No AI calls, credentials, portfolio uploads, or dashboard changes are required.
"""

import os
import time

from playwright.sync_api import Error, sync_playwright


APP_URL = os.environ.get(
    "STREAMLIT_APP_URL", "https://samuel-anyan-p-analytics.streamlit.app/"
)


def main():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        try:
            page = browser.new_page()
            page.set_default_timeout(5000)
            page.goto(APP_URL, wait_until="domcontentloaded", timeout=60000)
            deadline = time.monotonic() + 240
            wake_clicked = False
            while time.monotonic() < deadline:
                # Community Cloud can render the app inside an iframe.
                for frame in page.frames:
                    try:
                        wake = frame.get_by_role(
                            "button", name="Yes, get this app back up!", exact=True
                        )
                        if not wake_clicked and wake.is_visible():
                            wake.click()
                            wake_clicked = True
                            print("Requested Streamlit wake-up.", flush=True)

                        heading = frame.get_by_role(
                            "heading", name="Portfolio Analytics", exact=True
                        )
                        build = frame.get_by_role(
                            "heading", name="1. Build Your Portfolio", exact=True
                        )
                        if heading.is_visible() and build.is_visible():
                            # Keep the real Streamlit browser session open briefly.
                            page.wait_for_timeout(20000)
                            if heading.is_visible() and build.is_visible():
                                print("Dashboard rendered successfully.", flush=True)
                                return
                    except Error:
                        # Frames can detach or navigate as the sleeping app starts.
                        if page.is_closed():
                            raise
                page.wait_for_timeout(2000)
            raise RuntimeError("Dashboard did not render within four minutes.")
        finally:
            browser.close()


if __name__ == "__main__":
    main()
