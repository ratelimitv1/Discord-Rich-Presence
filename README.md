# Discord RPC Presence
A simple Discord Rich Presence script that displays a fake VS Code activity on your Discord profile — complete with a custom elapsed timer, details, state, and icons.

## Preview
```
🖥️  Visual Studio Code
    In BattlegroundGameworkspace — 234 problems found
    Working on map.py:3781:22
    342:36:34 elapsed
```

## Features
* Fake VS Code Rich Presence on your Discord profile
* Custom details, state, and elapsed timer
* Large and small image support (VS Code + Python icons)
* Auto-installs `pypresence` if not already installed
* Runs with a single command

## Files
```
main.py    # Main script
```

## Requirements
* Python 3.8+
* Discord desktop app (must be running)

## Installation
Clone the repository:
```bash
git clone <your-repo-url>
cd <your-folder>
```

Install dependencies:
```bash
pip install pypresence
```

> Or just run `main.py` — it will install `pypresence` automatically if missing.

## Configuration
All customization is at the top of `main.py`:

```python
DETAILS      = "In BattlegroundGameworkspace — 234 problems found"
STATE        = "Working on map.py:3781:22"
LARGE_IMAGE  = "vscode"
LARGE_TEXT   = "Visual Studio Code"
SMALL_IMAGE  = "python"
SMALL_TEXT   = "Python"
FAKE_ELAPSED = "342:36:34"
```

| Variable      | Description                                              |
| ------------- | -------------------------------------------------------- |
| `DETAILS`     | First line shown under the app name on your profile      |
| `STATE`       | Second line shown under details                          |
| `LARGE_IMAGE` | Key for the large presence image (Discord app asset)     |
| `LARGE_TEXT`  | Tooltip shown when hovering the large image              |
| `SMALL_IMAGE` | Key for the small presence icon                          |
| `SMALL_TEXT`  | Tooltip shown when hovering the small icon               |
| `FAKE_ELAPSED`| Timer shown as elapsed — format `HH:MM:SS` or `"now"`   |

### Elapsed Timer Format
```
"now"         →  starts timer from right now
"00:30"       →  30 minutes ago
"1:30:00"     →  1 hour 30 minutes ago
"342:36:34"   →  342 hours ago
```

### Custom Client ID
To use your own Discord application assets (custom images):
1. Go to [discord.com/developers/applications](https://discord.com/developers/applications)
2. Create a new application
3. Upload your images under **Rich Presence → Art Assets**
4. Copy the **Application ID** and paste it into `CLIENT_ID` in `main.py`

## Running
```bash
python main.py
```

Make sure Discord is open before running. Press `Ctrl+C` to stop.

## Notes
* Discord must be running on the same machine for the RPC connection to work.
* Presence updates every 15 seconds (Discord's minimum allowed interval).
* The elapsed timer is faked by back-calculating a past Unix timestamp — it does not actually count up from when the script starts.
