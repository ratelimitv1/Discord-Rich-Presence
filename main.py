import time
import os
import sys
from datetime import datetime

try:
    from pypresence import Presence
except ImportError:
    os.system("pip install pypresence")
    from pypresence import Presence

DETAILS = "In BattlegroundGameworkspace — 234 problems found"
STATE = "Working on map.py:3781:22"

LARGE_IMAGE = "vscode"
LARGE_TEXT = "Visual Studio Code"

SMALL_IMAGE = "python"
SMALL_TEXT = "Python"

FAKE_ELAPSED = "342:36:34"

CLIENT_ID = "1484804718600523887"

def parse_elapsed(elapsed_str: str) -> int:
    if elapsed_str.lower() == "now":
        return int(time.time())

    parts = elapsed_str.strip().split(":")
    parts = [int(p) for p in parts]

    if len(parts) == 3:
        h, m, s = parts
    elif len(parts) == 2:
        h, m, s = 0, parts[0], parts[1]
    else:
        h, m, s = 0, 0, parts[0]

    total_seconds = h * 3600 + m * 60 + s
    return int(time.time()) - total_seconds

def main():
    print("🎮 Connecting to Discord...")
    print("   Make sure Discord is open!\n")

    RPC = Presence(CLIENT_ID)

    try:
        RPC.connect()
    except Exception as e:
        print(f"❌ Could not connect to Discord: {e}")
        print("   Make sure Discord is running!")
        sys.exit(1)

    start_time = parse_elapsed(FAKE_ELAPSED)
    start_dt = datetime.fromtimestamp(start_time).strftime("%H:%M:%S")

    print("✅ Connected!")
    print(f"   Details : {DETAILS}")
    print(f"   State   : {STATE}")
    print(f"   Timer   : started at {start_dt} (elapsed: {FAKE_ELAPSED})")
    print("\n   Press Ctrl+C to stop\n")

    while True:
        try:
            RPC.update(
                details=DETAILS,
                state=STATE,
                start=start_time,
                large_image=LARGE_IMAGE,
                large_text=LARGE_TEXT,
                small_image=SMALL_IMAGE,
                small_text=SMALL_TEXT,
            )

            time.sleep(15)

        except KeyboardInterrupt:
            print("\n👋 Stopped presence.")
            RPC.close()
            break

        except Exception as e:
            print(f"❌ Error: {e}")
            time.sleep(15)

if __name__ == "__main__":
    main()