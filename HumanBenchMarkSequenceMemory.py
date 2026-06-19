from pyautogui import *
import pyautogui
import time
import keyboard
import random
import win32api,win32con

order = []
loopsSinceLast = 0
def click(x,y):
    win32api.SetCursorPos((x,y))
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,0,0)
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,0,0)
click(975,510)
while True:
    sleep(0.1)
    pic = pyautogui.screenshot(region = (771,209,396,402))
    loopsSinceLast +=1
    numWhite = 0
    for i in range(3):
        for j in range(3):
            if(pic.getpixel(((62+i*130),(81+j*120)))[0]!=37):
                numWhite+=1
    if(numWhite>1):
        numWhite = 0
        continue
    #print(str(numWhite))
    for i in range(3):
        for j in range(3):
            if(pic.getpixel(((62+i*130),(81+j*120)))[0]!=37):
                if len(order) == 0:
                    loopsSinceLast = 0
                    #print("First of this loop")
                    order.append(((833+i*130),(290+j*120)))
                    time.sleep(0.1)
                elif order[-1]!=((833+i*130),(290+j*120)):
                    loopsSinceLast = 0
                    #print("new added"+str(order[-1]))
                    order.append(((833+i*130),(290+j*120)))
                    time.sleep(0.03)
    numWhite = 0
    if(loopsSinceLast >7):
        for item in order:
            click(item[0],item[1])
            time.sleep(0.1)
        loopsSinceLast = 0
        order = []
        win32api.SetCursorPos((100,100))
        sleep(0.4)
    
