# PyBrowse

A lightweight desktop web browser built with Python and PyQt.

## Features

* 🌐 Browse the web using a desktop interface
* 🔖 Bookmark support
* 📜 History tracking
* ⬇️ Download management
* 🕵️ Incognito mode
* ⚙️ Browser settings
* 🧩 Extension support
* 🏠 Custom new tab page

## Requirements

Make sure you have Python installed.

Recommended:

* Python 3.10+
* PyQt6
* PyQt6-WebEngine

## Installation

1. Clone the repository:

```bash
git clone https://github.com/qojr3/PyBrowse/edit/main
cd PyBrowse
```

2. Install dependencies:

```bash
pip install PyQt6 PyQt6-WebEngine
```

3. Run the browser:

```bash
python main.py
```

## Project Structure

```
PyBrowse/
│
├── main.py                 # Main application launcher
├── browser.py              # Browser window and tabs
├── newtab.py               # New tab handling
├── PyBrowse_newtab.html     # New tab webpage
│
├── bookmarks.py            # Bookmark system
├── bookmarks_page.py       # Bookmark UI
├── bookmarks.json          # Saved bookmarks
│
├── history.py              # History system
├── history_page.py         # History UI
├── history.json            # Saved history
│
├── downloads.py            # Download manager
├── downloads_page.py       # Download UI
│
├── settings.py             # Browser settings
├── settings_page.py        # Settings UI
│
├── extensions.py           # Extension system
├── incognito.py            # Private browsing mode
```

## Using PyBrowse

### Opening the Browser

Run:

```bash
python main.py
```

The browser window will open and you can start browsing.

### Bookmarks

Bookmarks are saved automatically.

To add a bookmark:

1. Open a webpage
2. Use the bookmark option
3. The page will be saved

Bookmarks are stored in:

```
bookmarks.json
```

### History

Visited pages are saved automatically.

History is stored in:

```
history.json
```

### Incognito Mode

Incognito mode allows browsing without saving normal history.

## Settings

Browser settings can be changed from the settings page.

Settings control things like:

* Browser behavior
* Preferences
* Appearance options

## Development

To modify PyBrowse:

1. Edit the Python files
2. Run:

```bash
python main.py
```

3. Test your changes

Python files can be edited directly without rebuilding.

## Git Ignore

PyBrowse uses `.gitignore` to prevent unnecessary files from being uploaded.

Ignored files include:

```
__pycache__/
*.pyc
```

## Troubleshooting

### PyQt6-WebEngine not found

Install it:

```bash
pip install PyQt6-WebEngine
```

### Browser does not start

Check:

* Python version
* Installed dependencies
* Console errors

## License

Add your preferred license here.

## Credits

Created by the PyBrowse developer.
