"""CLI: demo | build <file.json> | grafico [out.svg] | serve | --version."""
import sys

from .core import build, demo_input, parse_input, print_report
from .grafico import grafico_svg
from .server import serve

USAGE = "usage: ara1754 <demo|build <file.json>|grafico [out.svg]|serve|--version>"


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        print(USAGE, file=sys.stderr)
        return 1
    cmd = args[0]
    if cmd in ("--version", "version"):
        print("ara1754 1.0.0")
    elif cmd == "demo":
        print_report(build(demo_input()))
    elif cmd == "build":
        if len(args) < 2:
            print("usage: ara1754 build <file.json>", file=sys.stderr)
            return 1
        try:
            with open(args[1], encoding="utf-8") as fh:
                text = fh.read()
        except OSError as exc:
            print(f"cannot read {args[1]}: {exc}", file=sys.stderr)
            return 1
        print_report(build(parse_input(text)))
    elif cmd == "grafico":
        svg = grafico_svg()
        if len(args) >= 2:
            with open(args[1], "w", encoding="utf-8", newline="\n") as fh:
                fh.write(svg)
            print(f"wrote {args[1]}")
        else:
            sys.stdout.write(svg)
    elif cmd == "serve":
        serve()
    else:
        print(USAGE, file=sys.stderr)
        return 1
    return 0
