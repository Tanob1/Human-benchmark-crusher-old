from pyautogui import *
import pyautogui
import time
import keyboard
from bs4 import BeautifulSoup
from selenium import webdriver
import win32api,win32con

def click(x,y):
    win32api.SetCursorPos((x,y))
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,0,0)
    time.sleep(0.02)
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,0,0) 
browser = webdriver.Chrome()
url = "https://humanbenchmark.com/tests/chimp"

result = browser.get(url)
browser.implicitly_wait(10)
x = 592
y = 216
numLoops = 4
while keyboard.is_pressed('q') == False:
    click(873,24)
    time.sleep(2)
    click(951,600)
    time.sleep(0.2)
    win32api.SetCursorPos((100,100))
    time.sleep(2)
    result = browser.page_source
    soup = BeautifulSoup(result,'html.parser')
    rows = soup.find_all(class_='css-k008qs')
    clickMatrix = [[0 for x in range(8)] for y in range(5)] 
    i = 0
    j = 0
    for item in rows:
        for thing in item.contents:
            if thing['class'][0]=='css-19b5rdt':
                clickMatrix[i][j] = int(thing['data-cellnumber'])
            j+=1
        i +=1
        j = 0
    numCount = 1
    numLoops+=1
    while numCount<numLoops and keyboard.is_pressed('q') == False:
        for k in range(len(clickMatrix)):
            for l in range(len(item)):
                if clickMatrix[k][l]==numCount:
                    click(x+(l*90)+45,y+(k*90)+45)
                    numCount +=1
                    time.sleep(0.02)
    time.sleep(0.2)

