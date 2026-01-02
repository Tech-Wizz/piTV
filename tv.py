import pyautogui
import webbrowser
import time
import os

pyautogui.FAILSAFE = False

url = "https://intraweb.company.com/dist/Shipping"

webbrowser.open(url)

time.sleep(60)

os.system('xdotool search --onlyvisible --class midori windowactivate')

pyautogui.press('f11')

# Get screen size

screen_width, screen_height = pyautogui.size()
print(screen_width)
print(screen_height)

# Move mouse to rest

pyautogui.moveTo(screen_width, screen_height)

while True:
    # Wait for 60 minutes (10=600 seconds)
    time.sleep(3600)
    # Execute the tab-reload command to refresh the page
    pyautogui.press('f5')
    print("Reloaded")
