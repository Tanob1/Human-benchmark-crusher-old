from pyautogui import *
import pyautogui
import time
import keyboard
from bs4 import BeautifulSoup
from selenium import webdriver
import win32api,win32con

browser = webdriver.Chrome()
url = "https://humanbenchmark.com/tests/number-memory"

result = browser.get(url)
browser.implicitly_wait(10)

def click(x,y):
    win32api.SetCursorPos((x,y))
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,0,0)
    time.sleep(0.02)
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,0,0)
time.sleep(2)
click(873,24)
time.sleep(50)
print('Starting')
time.sleep(2)
click(942,600)
time.sleep(0.2)

#numloops = 0
while keyboard.is_pressed('q') == False: 
    result = browser.page_source
    soup = BeautifulSoup(result,'html.parser')
    #print(soup.prettify())
    number = soup.find(class_='big-number')
    if number is not None:
        print(number.string)
        time.sleep(60)
        #numloops+=1
        pyautogui.write(number.string)
        time.sleep(0.5)
        keyboard.press_and_release('Enter')
        time.sleep(0.5)
        keyboard.press_and_release('Enter')
        time.sleep(0.4)
    time.sleep(0.5)
