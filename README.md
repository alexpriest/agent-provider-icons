# agent-provider-icons

A three-glyph font that puts the real OpenAI, Anthropic, and Gemini marks into terminal window and tab titles.

## Status

Shipped — a three-glyph font plus a few shell helpers, built for Ghostty.

## License

MIT

This is a tiny three-glyph font plus a few shell helpers. It was made for
[Ghostty](https://ghostty.org/), whose `window-title-font-family` setting can
render a custom title font while ordinary letters fall back to the system font.
The same font works anywhere else that can display private-use Unicode glyphs.

| Provider | Codepoint | Shell escape |
| --- | ---: | --- |
| OpenAI | `U+E900` | `$'\uE900'` |
| Anthropic | `U+E901` | `$'\uE901'` |
| Gemini | `U+E902` | `$'\uE902'` |

## Two-minute Ghostty setup

```sh
git clone https://github.com/alexpriest/agent-provider-icons.git
cd agent-provider-icons
./install.sh
```

Add this line to `~/.config/ghostty/config`:

```ini
window-title-font-family = "Agent Provider Icons"
```

Reload Ghostty with <kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>,</kbd>, then open a
new window. Source the examples from zsh or bash:

```sh
source /path/to/agent-provider-icons/examples/shell-titles.sh
gpt
claude
gemini
```

The wrappers use OSC 2 to set the terminal title before starting the provider's
CLI. Copy them into your shell configuration and adjust the names or commands to
fit your workflow.

## Use the pieces directly

```sh
OPENAI_ICON=$'\uE900'
ANTHROPIC_ICON=$'\uE901'
GEMINI_ICON=$'\uE902'

printf '\033]2;%s\007' "${OPENAI_ICON} GPT"
```

If you sync the same shell configuration across machines, check for the font
before inserting a glyph. [`examples/shell-titles.sh`](examples/shell-titles.sh)
does this and falls back to plain text instead of showing a missing-glyph box.

## Build from source

The committed font is reproducible from the three source SVGs:

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/build_font.py
python -m unittest discover -s tests
```

The build normalizes the three marks to a shared visual box without changing
their proportions. Tests verify the codepoint map, font names, glyph bounds, and
byte-for-byte reproducibility.

## Why a separate font?

[Simple Icons Font](https://github.com/simple-icons/simple-icons-font) already
turns the large Simple Icons catalog into fonts. This project is deliberately
smaller and opinionated: three provider marks, stable codepoints, normalized
metrics for tiny native title bars, a text-only fallback, and a tested Ghostty
recipe.

Other projects customize terminal titles or show agent lifecycle state. This
one does neither automatically; it only supplies recognizable provider marks
and the smallest useful integration surface.

## Support

- macOS and Linux installation
- Ghostty on macOS or GTK; Ghostty documents
  [`window-title-font-family`](https://ghostty.org/docs/config/reference#window-title-font-family)
  on both platforms
- zsh and bash examples

Windows is not supported by the installer yet, though the TTF itself is a
standard font file.

## Brand marks

This project is independent and is not endorsed by OpenAI, Anthropic, or
Google. The MIT license covers the project's code and documentation, not the
provider marks. See [TRADEMARKS.md](TRADEMARKS.md) for sources, attribution, and
usage guidance.

## License

Code and original documentation are available under the [MIT License](LICENSE).
