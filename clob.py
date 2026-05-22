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
    subprocess.run(["osascript", "-e", script], check=True)
    time.sleep(INTERVAL)
