#!/bin/sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
FONT_NAME=AgentProviderIcons-Regular.ttf
SOURCE_FONT="$SCRIPT_DIR/dist/$FONT_NAME"

if [ ! -f "$SOURCE_FONT" ]; then
  echo "error: built font not found at $SOURCE_FONT" >&2
  echo "run: python3 src/build_font.py" >&2
  exit 1
fi

case "$(uname -s)" in
  Darwin)
    FONT_DIR="$HOME/Library/Fonts"
    ;;
  Linux)
    DATA_HOME=${XDG_DATA_HOME:-"$HOME/.local/share"}
    FONT_DIR="$DATA_HOME/fonts"
    ;;
  *)
    echo "error: only macOS and Linux are currently supported" >&2
    exit 1
    ;;
esac

mkdir -p "$FONT_DIR"
install -m 0644 "$SOURCE_FONT" "$FONT_DIR/$FONT_NAME"

if [ "$(uname -s)" = Linux ] && command -v fc-cache >/dev/null 2>&1; then
  fc-cache -f "$FONT_DIR" >/dev/null
fi

echo "Installed Agent Provider Icons to:"
echo "  $FONT_DIR/$FONT_NAME"
echo
echo "Add this to your Ghostty config, then reload Ghostty:"
echo '  window-title-font-family = "Agent Provider Icons"'
echo
echo "Shell examples: $SCRIPT_DIR/examples/shell-titles.sh"
