# link_to_pdf

Paste a URL, get a PDF. A small Flask service that loads the page in headless
Chromium via Playwright and prints it — so JavaScript-rendered pages come out
looking like they do in a browser, not like raw HTML.

[![Flask](https://img.shields.io/badge/Flask-3.1-000000?logo=flask&logoColor=white)](requirements.txt)
[![Playwright](https://img.shields.io/badge/Playwright-1.52-2EAD33?logo=playwright&logoColor=white)](requirements.txt)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## Why Playwright and not requests

A `requests` + `pdfkit` pipeline renders the HTML as the server sent it, which for
most modern sites means an empty shell. Playwright runs the page's JavaScript and
waits for the network to settle first, so single-page apps render correctly.

## Run

```bash
pip install -r requirements.txt
playwright install chromium      # one-time: download the browser
python app.py                    # http://localhost:5000
```

| File | What |
|---|---|
| `app.py` | Flask routes and the download response |
| `scraper.py` | Playwright page load and PDF rendering |

## License

MIT — see [LICENSE](LICENSE).
