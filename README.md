# TokenChecker

![Go](https://img.shields.io/badge/Language-Go-00ADD8?style=flat-square&logo=go) ![Version](https://img.shields.io/badge/Version-5.0.0-blue?style=flat-square) ![Mode](https://img.shields.io/badge/Mode-Offline-green?style=flat-square) ![Purpose](https://img.shields.io/badge/Purpose-Educational-orange?style=flat-square)

**TokenChecker** is a lightweight, offline CLI utility written in Go for examining the *structure* of Discord-style token strings. Developed by [WQZX](https://github.com/wqzx0).

> [!IMPORTANT]
> **EDUCATIONAL PURPOSES ONLY — AUTHORIZED USE ONLY**
>
> This project is provided exclusively for learning, cybersecurity awareness, and testing with **synthetic, non-sensitive sample data**. Do not enter real credentials or use this software to collect, distribute, validate for account access, or misuse anyone's tokens. A format match does **not** mean a token is genuine or active.

## Preview

![TokenChecker terminal preview](assets/preview.webp)

## Features

- Fully local regular-expression format checks; **no Discord API calls**
- Colored CLI and ASCII-art banner
- Animated scan progress and timestamped results
- Partially masked results and automatic screen refresh
- No third-party Go dependencies

## Requirements

- [Go](https://go.dev/dl/) installed
- Terminal with ANSI color support (Windows Terminal recommended)

## Quick start

Repository: [https://github.com/wqzx0/TokenChecker](https://github.com/wqzx0/TokenChecker)

```text
git clone https://github.com/wqzx0/TokenChecker
cd TokenChecker
go run .
```

Enter a **synthetic** three-segment string when prompted; type `exit` to quit. For example, `example.test.value` is a shape-only sample, not a credential.

## Build on Windows

```text
go build -o TokenChecker.exe .
.\TokenChecker.exe
```

## How validation works

The current checker accepts three nonempty dot-separated parts, using only letters, digits, underscores, and hyphens (`^[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+$`). **This is a simple string-shape test, not a definitive Discord token format specification.**

| Result | Meaning |
| --- | --- |
| `VALID FORMAT` | Input matches this local expression; authenticity and activity are unknown. |
| `INVALID FORMAT` | Input does not match this local expression. |

## Security and privacy

- The program does not intentionally transmit, save, or authenticate credentials.
- Input is **visible while typing** and **partially visible in the output**, so do not supply secrets.
- Prefer fabricated inputs only; never commit secrets, screenshots of real tokens, or credential dumps.

## Disclaimer

TokenChecker is an independent educational project, not affiliated with or endorsed by Discord. Users are responsible for ensuring that any use complies with applicable law and platform policies. **An educational disclaimer does not guarantee exemption from GitHub's acceptable-use rules.**

## License

See [LICENSE](LICENSE).
