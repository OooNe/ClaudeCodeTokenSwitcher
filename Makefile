.PHONY: build clean install run deps

APP_NAME = TokenSwitcher
DIST_DIR = dist
BUILD_DIR = build
PYTHON = /opt/homebrew/bin/python3.11
PIP = $(PYTHON) -m pip

# Build .app bundle
build:
	$(PYTHON) setup.py py2app

# Install build dependencies
deps:
	$(PIP) install rumps py2app macholib

# Run app in development mode
run:
	$(PYTHON) app.py

# Install built app to /Applications
install: build
	cp -r $(DIST_DIR)/$(APP_NAME).app /Applications/

# Clean build artifacts
clean:
	rm -rf $(BUILD_DIR) $(DIST_DIR)
	rm -rf *.egg-info
