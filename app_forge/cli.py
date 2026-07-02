"""app-forge CLI: describe a one-line app idea, get a runnable FastAPI app back."""
from __future__ import annotations

import argparse
from pathlib import Path

from .generator import generate_app_spec
from .render import write_app


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="app-forge")
    sub = parser.add_subparsers(dest="command", required=True)

    new_cmd = sub.add_parser("new", help="Generate a new app from a one-line idea")
    new_cmd.add_argument("idea", help="One-line description of the app")
    new_cmd.add_argument(
        "--output", default="generated_apps", help="Output directory (default: generated_apps)"
    )
    new_cmd.add_argument("--model", default="claude-sonnet-5", help="Anthropic model to use")

    args = parser.parse_args(argv)

    if args.command == "new":
        print("Generating app with Claude...")
        spec = generate_app_spec(args.idea, model=args.model)
        app_dir = write_app(spec, Path(args.output))
        print(f"Wrote {app_dir}/")
        for f in sorted(app_dir.rglob("*")):
            if f.is_file():
                print(f"  {f.relative_to(app_dir)}")
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
