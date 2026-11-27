import pytesseract, pyperclip, time
from PIL import ImageGrab
pytesseract.pytesseract.tesseract_cmd = r'D:\Programas\Tesseract\tesseract.exe'

def description_replacer(text):
    desc_dict = {
        'Descrição do produto\n':'Descrição do Produto:<br><br>',
        'Características\n':'<br><br>Características:<br><br>',
        'Modo de usar\n':'<br><br>Modo de Usar:<br><br>',
        'PRINCIPAIS VANTAGENS\n':'<br><br>Principais Vantagens:<br><br>',"  ":" ",
        "*":";<br>- ", '\n':" ", "> ":">", " <":"<", '<br>;<br>':'<br>', ". ;":";",".;":";",
        "<br><br><br>":"<br><br>"
    }
    for key, value in desc_dict.items():
        while key in text:
            text = str(text).replace(key, value)
    for key, value in desc_dict.items():
        while key in text:
            text = str(text).replace(key, value)
    return text

def description():
    print("\n_____________________________________\n")
    text = None
    final_text = ""
    try:
        while True:
            try:
                text = str(pytesseract.image_to_string(ImageGrab.grabclipboard(), lang='por')).replace('\f', "")
                check = True
            except:
                check = False

            if type(text) == str and check == True:
                print(text)
                print("_____________________________________\n")
                pyperclip.copy(text)
                time.sleep(0.5)
                final_text = final_text + " " + text
            else:
                time.sleep(0.5)
    except KeyboardInterrupt:
        pass
    final_text = description_replacer(final_text)
    pyperclip.copy(final_text)

if __name__ == "__main__":
    #kind = input("Digite (d) para Descrições ou (e) para Especificações\n").lower()
    kind = "d"
    if kind == 'd':
        description()
