"""Generate quote videos; publishing requires the explicit --upload flag."""

import argparse
from quotegen.pipeline import run


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count", type=int, default=1, help="number of videos (default: 1)")
    parser.add_argument("--title", default="DailyQuotes", help="title used for uploads")
    parser.add_argument("--upload", action="store_true", help="upload to TikTok and YouTube")
    args = parser.parse_args(argv)
    if args.count < 1:
        parser.error("--count must be at least 1")
    run(count=args.count, upload=args.upload, title=args.title)
