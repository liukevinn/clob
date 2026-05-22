#!/usr/bin/env python3
import subprocess
import time

RECIPIENT = "Clayton Liu"
MESSAGE = "hello clob"
INTERVAL = 10 * 60  # 10 minutes in seconds

script = f'''tell application "Messages"
    repeat with c in chats
        repeat with p in participants of c
            if name of p = "{RECIPIENT}" then
                send "{MESSAGE}" to c
                return
            end if
        end repeat
    end repeat
end tell
'''

while True:
    sent_at = time.strftime("%Y-%m-%d %H:%M:%S")
    subprocess.run(["osascript", "-e", script], check=True)
    print(f"[{sent_at}] Sent message to {RECIPIENT}")

    elapsed = 0
    while elapsed < INTERVAL:
        remaining = INTERVAL - elapsed
        next_at = time.strftime("%H:%M:%S", time.localtime(time.time() + remaining))
        print(f"  Next message in {remaining}s (at {next_at})", end="\r", flush=True)
        time.sleep(5)
        elapsed += 5
    print()
