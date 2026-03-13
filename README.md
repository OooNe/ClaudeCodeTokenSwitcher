# TokenSwitcher

macOS menu bar application for switching Claude API presets. Built with [rumps](https://github.com/jaredks/rumps).

## Features

- Quick access to Claude API presets from menu bar
- Automatic detection of currently active preset
- Updates `~/.claude/settings.json` with selected preset values

## Configuration

### ~/.claude/presets.json

Create this file with your presets:

```json
{
  "Production": {
    "ANTHROPIC_BASE_URL": "https://api.anthropic.com",
    "ANTHROPIC_AUTH_TOKEN": "sk-ant-..."
  },
  "Development": {
    "ANTHROPIC_BASE_URL": "https://dev.example.com",
    "ANTHROPIC_AUTH_TOKEN": "sk-dev-..."
  }
}
```

## Requirements

- macOS
- Python 3.11 (Homebrew recommended)

## Development

Run the app directly:

```bash
make run
```

## Building

Install dependencies:

```bash
make deps
```

Build the .app bundle:

```bash
make build
```

The built application will be in `dist/TokenSwitcher.app`.

## Installation

Build and install to /Applications:

```bash
make install
```

Or manually copy `dist/TokenSwitcher.app` to your Applications folder.

## Makefile targets

| Target    | Description                          |
|-----------|--------------------------------------|
| `build`   | Build .app bundle                    |
| `deps`    | Install build dependencies           |
| `run`     | Run app in development mode          |
| `install` | Build and install to /Applications   |
| `clean`   | Remove build artifacts               |
