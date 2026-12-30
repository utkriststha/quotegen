# QuoteGen

Generate portrait quote videos from ZenQuotes, Pexels background footage, and
local music. QuoteGen overlays text on a blurred video and exports a 1080 × 1920
MP4, up to 35 seconds long. Optional integrations upload to TikTok and YouTube.

## Setup

Use **Python 3.11** (3.10 is also supported) and install FFmpeg. On macOS,
`brew install ffmpeg`; on Ubuntu, `sudo apt-get install ffmpeg`.

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) first.

```sh
uv sync --locked
uv run python -m nltk.downloader stopwords punkt punkt_tab wordnet
cp .env.example .env
```

`uv sync --locked` creates and manages `.venv` using the Python version in
`.python-version`. `uv run` uses that environment without manual activation.

Set `PEXELS_API_KEY` in `.env`, using a key from
[Pexels](https://www.pexels.com/api/). The default quote provider is
[ZenQuotes](https://zenquotes.io/); `NINJAS_API_KEY` is only needed when calling
the alternative `get_random_quote()` helper.

Add music to `audios/` (see [audio setup](audios/README.md)). Use tracks at least
35 seconds long. The included Roboto fonts retain their
[Apache 2.0 license](fonts/Roboto/LICENSE.txt).

Run commands from the repository root. Dependencies retain MoviePy 1.x because
the code uses `moviepy.editor`. Pillow is kept below 10 for MoviePy's legacy
resizing API, and NumPy below 2 for compatibility. Python 3.12+ is not currently
supported by this dependency combination.

## Generate videos

```sh
uv run quotegen --help
uv run quotegen
uv run quotegen --count 6
```

The default generates one local video and **does not upload**. Outputs and quote
history are stored in `output/`; intermediate downloads are removed after a
successful render. Required runtime directories are created automatically.

Generation requires internet access and available quote/video API quota. Quote
requests stop after five duplicate results; quote history currently records a
quote when fetched, even if rendering subsequently fails. Review the provider's
attribution requirements, rate limits, and media licenses before publishing.

## Optional publishing

```sh
uv run quotegen --count 1 --upload --title DailyQuotes
```

This explicitly attempts uploads to both services. YouTube uploads are **public**;
TikTok uploads use **SELF_ONLY**. Review these settings in the respective modules
before using publishing. Platform approval and account permissions may be needed.

- **YouTube:** enable the YouTube Data API and create a Desktop OAuth client.
  Save its downloaded JSON as `credentials/youtube_client_secret.json`.
  The first upload opens a browser for consent and saves a local credential
  pickle. Only use credential pickles created locally by this application.
- **TikTok:** obtain an access token with the required Content Posting API
  permissions. Create `credentials/tiktok_access_token.json` containing
  `{"access_token": "YOUR_ACCESS_TOKEN"}`. Token provisioning and renewal are
  manual; the current uploader submits a single chunk and is subject to TikTok's
  upload size limits.

Live platform integration is not covered by the automated tests. Imports do not
start the generation pipeline. Keep credentials private: `.env`, credential
files, downloaded media, generated output, logs, and local audio are ignored.

## Development

```sh
uv run python -m unittest discover -s tests -v
uv run python -m compileall -q quotegen main.py tests
```

Use `uv add PACKAGE` or `uv remove PACKAGE` to change dependencies.
Commit the resulting `pyproject.toml` and `uv.lock` changes. Use `uv lock --upgrade`
when intentionally updating resolved dependency versions.

GitHub Actions uses uv and runs these checks on Python 3.10 and 3.11. Tests mock network
requests and uploads; no real credentials are needed.

## Project structure

```text
quotegen/
├── __init__.py
├── __main__.py       # python -m quotegen entry point
├── cli.py            # command-line arguments
├── pipeline.py       # generation workflow
├── quotes.py         # quote providers
├── text.py           # keywords and hashtags
├── storage.py        # quote history, logs, and token loading
├── files.py          # intermediate-file cleanup
├── media/
│   ├── quote_image.py
│   ├── download_video.py
│   ├── author_image.py
│   └── render.py
└── publishing/
    ├── upload.py      # coordinates platform uploads
    ├── youtube.py
    └── tiktok.py
tests/                # CLI, storage, quotes, and pipeline tests
main.py               # compatibility launcher
```

Use `uv run quotegen` or `uv run python -m quotegen` from the repository root.
`uv run python main.py` remains supported. Assets (`audios/`, `fonts/`), local
credentials, downloads, and output retain their existing paths outside the package.
`config.ini` is a legacy file and is not read by the current pipeline.

No license has been chosen for the application source. Choose one before offering
it as open-source software; the font license applies only to the bundled fonts.
