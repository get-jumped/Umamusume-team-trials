import pyautogui
import time

time.sleep(3)  # time to switch to the game window

def locate(name):
    try:
        res = pyautogui.locateOnScreen(name, confidence=0.8)
    except pyautogui.ImageNotFoundException:
        res = None

    return res


def readText():
    pass

header = locate('header.png')
if header is None:
    print("Template not found on screen")
else:
    print("HEADER Found at:", header)
    pyautogui.moveTo(header)

close = locate('close.png')
if close is None:
    print("Template not found on screen")
else:
    print("CLOSE Found at:", close)
    pyautogui.moveTo(pyautogui.center(close))

boxleft = int(header.left)
boxtop = int(header.top + header.height)
boxWidth = int(header.width)
boxHeight = int((close.top) - (header.top + header.height))

# Format: region=(left, top, width, height)
im = pyautogui.screenshot(region=(boxleft, boxtop, boxWidth, boxHeight))

im.save('test.png')


# probably what I need to do is get title and close button
# use those to determine how big the area is where the scores are
# then screenshot using pyautogui and OCR to get the text for the stats
# maybe use pyautogui.scroll to get the data easyocr