# Voice Note Silence

[![make.fun competition](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/c/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/nexrodestro/nexro-group-chat-ender-cr6/rank.svg)](https://make.fun/c/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/nexrodestro/nexro-group-chat-ender-cr6/reward.svg)](https://make.fun/c/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.x-blue.svg)](https://www.python.org/)

One reply, 25 words or fewer, that ends any group-chat argument — not by
winning it, but by making the next reply too expensive to send:

> Whoever replies next must fairly summarize everyone's argument in a voice note. Silence in 3, 2, 1...

Nobody wants to fairly summarize their opponents out loud in a voice
note, so the chat goes quiet. The countdown predicts the silence, and
the silence proves the line right.

Competition: https://make.fun/c/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26

## Usage

```bash
python3 main.py output.txt
cat output.txt
```

With no argument it writes to `/output/entry.txt`. The program is
deterministic: it always writes the same line plus a newline, and
asserts the line is at most 25 words (it is 17).

## Files

- `main.py` — the program.
- `prompt.txt` — the competition prompt and chosen line.
- `candidates.md` — candidate lines considered and why the winner wins.

## License

MIT — see [LICENSE](LICENSE).
