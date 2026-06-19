from pyautogui import *
import pyautogui
import time
import keyboard
from pytesseract import *
import pytesseract
from PIL import Image
import win32api,win32con

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract'

seenText = []

time.sleep(2)
def click(x,y):
    win32api.SetCursorPos((x,y))
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,0,0)
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,0,0)
while keyboard.is_pressed('q') == False: 
    pic = pyautogui.screenshot(region = (753,337,300,70))
    imageText = pytesseract.image_to_string(pic)
    inText = False
    for item in seenText:
        if item == imageText:
            inText = True
            click(905,460)
            break
    
    if not inText:
        seenText.append(imageText)
        click(1038,464)
    time.sleep(0.1)
