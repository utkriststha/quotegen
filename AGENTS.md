# Repository Guidelines

## Project Structure & Module Organization

QuoteGen generates portrait quote videos and uploads them to social platforms.

- `quotegen/cli.py` handles arguments; `quotegen/pipeline.py` orchestrates generation.
- `quotegen/quotes.py`, `text.py`, `storage.py`, and `files.py` handle providers, text, persistence, and cleanup.
- `quotegen/media/` contains downloads, quote image creation, and video rendering.
- `quotegen/publishing/` contains the upload coordinator and platform integrations.
- `main.py` is a compatibility launcher; `quotegen/__main__.py` supports module execution.
- `audios/` and `fonts/` contain assets; `downloads/`, `output/`, and `logs/` are runtime directories. Authentication material stays in `credentials/`.
- `tests/` groups tests by CLI, storage, quotes, and pipeline responsibilities.

## Build, Test, and Development Commands

Run commands from the repository root because scripts use relative paths.

- `uv sync --locked`: install dependencies and create the managed `.venv` environment.
- `uv run python -m compileall -q quotegen main.py tests`: check Python syntax without running the pipeline.
- `uv run quotegen`: generate one local video. Add `--count 6` for six videos; uploads require `--upload` and configured credentials.

Install dependencies with `uv sync --locked` using Python 3.10 or 3.11. `pyproject.toml` pins MoviePy 1.x and compatible Pillow/NumPy versions. Rendering also needs FFmpeg; keyword extraction requires NLTK data as listed in README.md.

## Coding Style & Naming Conventions

Use four-space indentation and `snake_case` for functions and variables. Use snake_case module filenames and package-qualified imports within `quotegen`. Prefer explicit imports and small functions separating network requests, rendering, and filesystem operations. No formatter or linter is configured.

## Testing Guidelines

GitHub Actions runs syntax checks and isolated unittest tests on Python 3.10 and 3.11. No coverage threshold is configured. Add isolated tests under `tests/test_*.py`, using `unittest` and mocks for network calls, credentials, and uploads. Run them with `uv run python -m unittest discover -s tests`. Use temporary directories for file operations. For rendering changes, inspect a short local sample for text readability, portrait dimensions, and audio synchronization.

## Commit & Pull Request Guidelines

Git history is unavailable in this checkout, so no existing commit convention can be verified. Use concise imperative subjects, such as `Fix duplicate quote handling`. PRs should describe behavior changes, validation, configuration needs, and related issues; include a sample frame for visual changes.

## Security & Configuration

Keep `.env`, OAuth secrets, tokens, and credential pickles out of commits. Configure `PEXELS_API_KEY` and, when using API Ninjas, `NINJAS_API_KEY`. Avoid committing generated videos, temporary downloads, or logs with sensitive data.
