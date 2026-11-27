import csv
import time
import pytesseract
from datetime import datetime
from pynput.keyboard import Key, Controller
from PIL import Image, ImageGrab

time.sleep(2)

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
im666 = ImageGrab.grab(bbox=(215, 225, 979, 552))

text_temp666 = str(pytesseract.image_to_string(im666, lang='eng'))
im666.save('teste3.jpg')
teste = 321
print(text_temp666)
