from PIL import Image, ImageGrab
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r'C:\Users\example-user\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'

im = ImageGrab.grab(bbox=(100,100,200,200))
im.save('teste.jpg')

text_temp = str(pytesseract.image_to_string(im, lang='eng')).replace('\n\n', " - ").replace("\n", " ")
print(text_temp)
