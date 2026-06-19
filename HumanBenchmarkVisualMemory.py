from pyautogui import *
import pyautogui
import time
import keyboard
import random
import win32api,win32con

time.sleep(2)

def click(x,y):
    win32api.SetCursorPos((x,y))
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,0,0)
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,0,0)
click(947,500)
time.sleep(1)
while keyboard.is_pressed('q') == False:
    pic = pyautogui.screenshot(region = (755,217,392,393))
    time.sleep(2)
    width,height = pic.size
    for x in range(0,width,20):
        for y in range(0,height,20):
            r,g,b = pic.getpixel((x,y))
            if b == 255:
                click(x+755,y+217)
                time.sleep(0.005)
    time.sleep(2)
