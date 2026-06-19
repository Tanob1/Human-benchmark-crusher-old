from pyautogui import *
import pyautogui
import time
import keyboard
import random
import win32api,win32con

time.sleep(2)

while keyboard.is_pressed('q')== False:
    if(pyautogui.pixel(419,354)[0]==75):
        win32api.SetCursorPos((419,354))
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,0,0)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,0,0)

