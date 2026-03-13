# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

macOS menu bar application for switching Claude API presets. Built with [rumps](https://github.com/jaredks/rumps).

## Development Commands

```bash
# Install dependency
pip install rumps

# Run the application
python app.py
```

## Configuration Files

### ~/.claude/presets.json
Defines available presets:
```json
{
  "preset_name": {
    "ANTHROPIC_BASE_URL": "https://...",
    "ANTHROPIC_AUTH_TOKEN": "sk-..."
  }
}
```

### ~/.claude/settings.json
Claude Code settings file - the app updates the `env` key with selected preset values.

## Architecture

- `TokenSwitcher` class extends `rumps.App`
- Reads presets from `~/.claude/presets.json`
- Detects current preset by matching env values in `~/.claude/settings.json`
- Active preset marked with checkmark (state = 1)
- Handles missing/invalid presets.json with error messages in menu
