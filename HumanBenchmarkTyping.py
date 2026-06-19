from pyautogui import *
import pyautogui
import time
from pytesseract import *
import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract'

time.sleep(2)

pic = pyautogui.screenshot(region = (485,355,968,180))
pic.save(r"C:\Users\belfo\Documents\Python code stuff\savedimage.png")
imageText = pytesseract.image_to_string(pic)
imageText = " ".join(imageText.split())
pyautogui.write(imageText)
