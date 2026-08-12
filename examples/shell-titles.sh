# Source this file from zsh or bash, or copy the pieces you want into your own
# shell configuration.

case "$(uname -s)" in
  Darwin) provider_icon_font="$HOME/Library/Fonts/AgentProviderIcons-Regular.ttf" ;;
  Linux) provider_icon_font="${XDG_DATA_HOME:-$HOME/.local/share}/fonts/AgentProviderIcons-Regular.ttf" ;;
  *) provider_icon_font="" ;;
esac

if [ -n "$provider_icon_font" ] && [ -f "$provider_icon_font" ]; then
  PROVIDER_ICON_OPENAI=$'\uE900'
  PROVIDER_ICON_ANTHROPIC=$'\uE901'
  PROVIDER_ICON_GEMINI=$'\uE902'
else
  PROVIDER_ICON_OPENAI=""
  PROVIDER_ICON_ANTHROPIC=""
  PROVIDER_ICON_GEMINI=""
fi

set_terminal_title() {
  [ "${TERM_PROGRAM:-}" = ghostty ] && printf '\033]2;%s\007' "$1"
}

# Rename or adapt these wrappers to match your own workflow.
gpt() {
  set_terminal_title "${PROVIDER_ICON_OPENAI} GPT"
  command codex "$@"
}

claude() {
  set_terminal_title "${PROVIDER_ICON_ANTHROPIC} Claude"
  command claude "$@"
}

gemini() {
  set_terminal_title "${PROVIDER_ICON_GEMINI} Gemini"
  command gemini "$@"
}
