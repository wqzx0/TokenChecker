"""Offline, synthetic three-part string format checker."""

import argparse
import getpass
import os
import re
import shutil
import sys
import time
import warnings
from datetime import datetime

VERSION = "5.0.0"
PATTERN = re.compile(r"[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+){2}")
RESET = "\033[0m"
BANNER = """      ████████╗ ██████╗ ██╗  ██╗███████╗███╗   ██╗
      ╚══██╔══╝██╔═══██╗██║ ██╔╝██╔════╝████╗  ██║
         ██║   ██║   ██║█████╔╝ █████╗  ██╔██╗ ██║
         ██║   ██║   ██║██╔═██╗ ██╔══╝  ██║╚██╗██║
         ██║   ╚██████╔╝██║  ██╗███████╗██║ ╚████║
         ╚═╝    ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═══╝

 ██████╗██╗  ██╗███████╗ ██████╗██╗  ██╗███████╗██████╗
██╔════╝██║  ██║██╔════╝██╔════╝██║ ██╔╝██╔════╝██╔══██╗
██║     ███████║█████╗  ██║     █████╔╝ █████╗  ██████╔╝
██║     ██╔══██║██╔══╝  ██║     ██╔═██╗ ██╔══╝  ██╔══██╗
╚██████╗██║  ██║███████╗╚██████╗██║  ██╗███████╗██║  ██║
 ╚═════╝╚═╝  ╚═╝╚══════╝ ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝"""


def supports_color() -> bool:
    if not sys.stdout.isatty() or os.getenv("NO_COLOR") or os.getenv("TERM") == "dumb":
        return False
    if os.name != "nt":
        return True

    import ctypes

    kernel = ctypes.windll.kernel32
    handle = kernel.GetStdHandle(-11)
    mode = ctypes.c_uint()
    return bool(
        kernel.GetConsoleMode(handle, ctypes.byref(mode))
        and kernel.SetConsoleMode(handle, mode.value | 0x0004)
    )


def style(text: str, code: str, color: bool) -> str:
    return f"\033[{code}m{text}{RESET}" if color else text


def show_result(valid: bool, color: bool) -> None:
    verdict = "✓  VALID TOKEN" if valid else "✕  INVALID TOKEN"
    if color:
        start = (0, 255, 0) if valid else (255, 0, 0)
        letters = []
        for index, character in enumerate(verdict):
            ratio = index / (len(verdict) - 1)
            rgb = [round(channel + (255 - channel) * ratio) for channel in start]
            letters.append(f"\033[1;38;2;{rgb[0]};{rgb[1]};{rgb[2]}m{character}")
        verdict = "".join(letters) + RESET
    scope = style("·  Format only", "37", color)
    print(f"  {verdict}  {scope}\n")


def header(color: bool, refresh: bool) -> None:
    columns = shutil.get_terminal_size().columns
    rows = BANNER.splitlines()
    width = max(map(len, rows))
    caption = f"TOKEN CHECKER  ║  WQZX  ║  v{VERSION}"
    if color and refresh:
        print("\033[2J\033[H", end="")

    if columns >= width:
        margin = " " * ((columns - width) // 2)
        print()
        for index, row in enumerate(rows):
            # Cyan at the top, deep blue at the bottom.
            fraction = index / (len(rows) - 1)
            green = round(224 - 177 * fraction)
            print(margin + style(row, f"1;38;2;0;{green};255", color))
        rule = "═" * width
        for line in (rule, caption.center(width), rule):
            print(margin + style(line, "1;38;2;54;113;255", color))
    else:
        print(style(f"TokenChecker  /  WQZX  /  v{VERSION}", "1;94", color))

    print()


def masked_sample(sample: str) -> str:
    visible = len(sample) // 2
    prefix = re.sub(r"[^A-Za-z0-9_.-]", "*", sample[:visible])
    return prefix + "*" * (len(sample) - visible)


def read_sample(color: bool) -> str:
    # Suppress terminal echo before reading so pasted text never appears in full.
    prompt = "  " + style("Paste token here :", "1;97", color) + " "
    with warnings.catch_warnings():
        warnings.simplefilter("error", getpass.GetPassWarning)
        sample = getpass.getpass(prompt).strip()
    if sample and sample.casefold() != "exit":
        marker = style("❯", "1;96", color)
        print(f"  {marker}  {masked_sample(sample)}")
    return sample


def animate(message: str, duration: float, color: str) -> None:
    frames = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
    end = time.monotonic() + duration
    index = 0
    while time.monotonic() < end:
        frame = frames[index % len(frames)]
        print(f"\r{color}{frame}{RESET} {message}", end="", flush=True)
        time.sleep(0.08)
        index += 1
    print("\r\033[2K", end="", flush=True)


def check_format(sample: str) -> bool:
    """Check the three-part syntax locally, without authenticating the sample."""
    return PATTERN.fullmatch(sample) is not None


def main() -> int:
    parser = argparse.ArgumentParser(description="Check synthetic three-part strings offline.")
    parser.add_argument("--version", action="version", version=f"TokenChecker {VERSION}")
    parser.add_argument("--no-animation", action="store_true", help="Skip the progress animation.")
    args = parser.parse_args()
    interactive = sys.stdin.isatty() and sys.stdout.isatty()
    color = interactive and supports_color()
    animated = color and not args.no_animation
    if interactive:
        header(color, animated)

    try:
        while True:
            sample = read_sample(color) if interactive else input().strip()
            if sample.casefold() == "exit":
                break
            if not sample:
                continue
            valid = check_format(sample)
            del sample
            if animated:
                animate("Checking format...", 1.2, "\033[96m")
            result = "VALID TOKEN" if valid else "INVALID TOKEN"
            message = f"{result} (format only)"
            if interactive:
                show_result(valid, color)
            else:
                print(f"[{datetime.now():%H:%M:%S}] {message}")
    except EOFError:
        pass
    except KeyboardInterrupt:
        print("\nSession interrupted.")
        return 130
    except getpass.GetPassWarning:
        print("Cannot hide input in this terminal.", file=sys.stderr)
        return 1
    if interactive:
        print("Session terminated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
