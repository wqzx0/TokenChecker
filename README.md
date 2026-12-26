# TokenChecker

A small Python CLI for checking the format of synthetic three-part strings offline. It uses only the Python standard library.

![TokenChecker v5.0.0 showing a masked sample and a format-only result](assets/preview.png)

## Quick start

With Python 3 installed, run the following in a terminal.

```sh
git clone https://github.com/wqzx0/TokenChecker.git
cd TokenChecker
python main.py
```

Use `python3` if that's your Python 3 command. Enter `demo.part_2.test-3` and press Enter. The terminal hides your input, then displays a partially masked copy. Type `exit` to quit.

> **Use synthetic samples only.** The first half of each sample may be visible on screen. A `VALID TOKEN` result confirms syntax only. TokenChecker never contacts a service or checks whether credentials work.

## Format rules

Each sample must contain exactly three nonempty parts separated by dots. Each part accepts ASCII letters, digits, underscores and hyphens.

| Sample | Result | Reason |
| --- | --- | --- |
| `demo.part_2.test-3` | Valid | All three parts match |
| `demo..test` | Invalid | Empty middle part |
| `demo.part.test!` | Invalid | Unsupported character |

## Terminal options

- `python main.py --no-animation` skips the progress animation.
- `python main.py --version` prints the installed version.
- `python main.py < samples.txt` reads one sample per line and prints timestamped results.
