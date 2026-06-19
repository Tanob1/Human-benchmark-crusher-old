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
click(951,383)
while keyboard.is_pressed('q') == False:
    pic = pyautogui.screenshot(region = (2,168,1880,480))
    
    width,height = pic.size
    if pic.getpixel((833,374))[0] == 51:
        exit()
    for x in range(0,width,5):
        for y in range(0,height,5):
            r,g,b = pic.getpixel((x,y))
            if b == 255:
                click(x+2,y+168)
                time.sleep(0.005)
                break
        else:
            continue
        break
