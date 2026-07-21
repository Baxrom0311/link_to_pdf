import tempfile
from playwright.sync_api import sync_playwright


def fetch_and_convert_to_pdf(url: str) -> str:
    """Open Claude share link, bypass Cloudflare, convert to PDF."""
    with sync_playwright() as p:
        # Step 1: Headed Chrome to bypass Cloudflare
        browser = p.chromium.launch(headless=False, channel="chrome")
        page = browser.new_page()

        try:
            page.goto(url, timeout=60000, wait_until="commit")
        except Exception:
            pass

        for _ in range(45):
            page.wait_for_timeout(1000)
            try:
                text = page.inner_text("body")
                if "security verification" not in text.lower() and "just a moment" not in text.lower() and len(text) > 500:
                    break
            except Exception:
                pass
        else:
            browser.close()
            raise TimeoutError("Sahifa yuklanmadi. Cloudflare challengeni o'tib bo'lmadi.")

        html = page.content()
        browser.close()

        # Step 2: Headless Chromium to generate PDF from HTML
        browser2 = p.chromium.launch(headless=True)
        page2 = browser2.new_page()
        page2.set_content(html, wait_until="domcontentloaded")
        page2.wait_for_timeout(1000)

        pdf_path = tempfile.mktemp(suffix=".pdf")
        page2.pdf(path=pdf_path, format="A4", print_background=True)
        browser2.close()

    return pdf_path
