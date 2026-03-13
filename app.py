import rumps
import json
import os
from pathlib import Path


PRESETS_PATH = Path.home() / ".claude" / "presets.json"
SETTINGS_PATH = Path.home() / ".claude" / "settings.json"
REQUIRED_KEYS = ["ANTHROPIC_BASE_URL", "ANTHROPIC_AUTH_TOKEN"]


class TokenSwitcher(rumps.App):
    def __init__(self):
        super(TokenSwitcher, self).__init__("🔑")
        self.presets = {}
        self.current_preset = None
        self.error_message = None
        self.load_presets()
        self.load_current_settings()
        self.build_menu()

    def load_presets(self):
        """Load presets from ~/.claude/presets.json"""
        self.presets = {}
        self.error_message = None

        if not PRESETS_PATH.exists():
            self.error_message = "presets.json not found"
            return

        try:
            with open(PRESETS_PATH, "r") as f:
                data = json.load(f)

            if not isinstance(data, dict):
                self.error_message = "Invalid structure: expected JSON object"
                return

            for name, config in data.items():
                if not isinstance(config, dict):
                    self.error_message = f"Invalid preset structure: {name}"
                    return
                for key in REQUIRED_KEYS:
                    if key not in config:
                        self.error_message = f"Preset {name}: missing {key}"
                        return

            self.presets = data

        except json.JSONDecodeError as e:
            self.error_message = f"JSON parse error: {e.msg}"
        except Exception as e:
            self.error_message = f"Read error: {str(e)}"

    def load_current_settings(self):
        """Load current settings to detect active preset"""
        self.current_preset = None

        if not SETTINGS_PATH.exists():
            return

        try:
            with open(SETTINGS_PATH, "r") as f:
                settings = json.load(f)

            env = settings.get("env", {})

            for name, config in self.presets.items():
                if all(config.get(key) == env.get(key) for key in REQUIRED_KEYS):
                    self.current_preset = name
                    break

        except (json.JSONDecodeError, Exception):
            pass

    def build_menu(self):
        """Build the menu with presets"""
        self.menu.clear()

        if self.error_message:
            error_item = rumps.MenuItem(f"⚠️ {self.error_message}")
            error_item.set_callback(None)
            self.menu.add(error_item)
            self.menu.add(None)
            self.menu.add(rumps.MenuItem("Refresh", callback=self.refresh))
            return

        if not self.presets:
            empty_item = rumps.MenuItem("No presets")
            empty_item.set_callback(None)
            self.menu.add(empty_item)
            self.menu.add(None)
            self.menu.add(rumps.MenuItem("Refresh", callback=self.refresh))
            return

        for name in self.presets.keys():
            item = rumps.MenuItem(name, callback=self.select_preset)
            if name == self.current_preset:
                item.state = 1  # checkmark
            self.menu.add(item)

        self.menu.add(None)
        self.menu.add(rumps.MenuItem("Refresh", callback=self.refresh))

    def select_preset(self, sender):
        """Handle preset selection"""
        preset_name = sender.title
        preset_config = self.presets.get(preset_name)

        if not preset_config:
            rumps.alert("Error", f"Preset not found: {preset_name}")
            return

        try:
            settings = {}
            if SETTINGS_PATH.exists():
                with open(SETTINGS_PATH, "r") as f:
                    settings = json.load(f)

            if "env" not in settings:
                settings["env"] = {}

            for key in REQUIRED_KEYS:
                settings["env"][key] = preset_config[key]

            SETTINGS_PATH.parent.mkdir(parents=True, exist_ok=True)
            with open(SETTINGS_PATH, "w") as f:
                json.dump(settings, f, indent=2)

            self.current_preset = preset_name
            self.build_menu()

            rumps.notification(
                "Token Switcher",
                f"Activated preset: {preset_name}",
                ""
            )

        except Exception as e:
            rumps.alert("Write error", str(e))

    def refresh(self, _):
        """Refresh presets and settings"""
        self.load_presets()
        self.load_current_settings()
        self.build_menu()
        rumps.notification("Token Switcher", "Refreshed", "")


if __name__ == "__main__":
    TokenSwitcher().run()
