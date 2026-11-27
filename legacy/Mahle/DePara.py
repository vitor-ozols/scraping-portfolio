def Limpar(Variavel):
    Lista_Delimitadores = [".",",",":",";","-","_","|","\\","/","+"," "]
    for i in Lista_Delimitadores:
        Variavel = Variavel.replace(i,"")
    return Variavel

def Orto(Variavel):
    Variavel = Variavel.replace("Á","A").replace("À","A").replace("Ã","A").replace("Â","A").replace("Ä","A").replace("È","E").replace("É","E").replace("Ê","E").replace("Ë","E").replace("Í","I").replace("Ì","I").replace("Î","I").replace("Ï","I").replace("Ú","U").replace("Ù","U").replace("Û","U").replace("Ü","U").replace("Ó","O").replace("Ò","O").replace("Õ","O").replace("Ô","O").replace("Ö","O")
    return Variavel

re = open('re.txt', encoding='utf-8').read().split('\n')
mh = open('mh.txt', encoding='utf-8').read().split('\n')

for m in mh:
    m = Orto(Limpar(m))
    for r in re:
        r = Orto(Limpar(r))
        if r.find(m) > -1 or m.find(r) > -1:
            txt = open('result.txt', 'a', encoding='utf-8')
            txt.write(r + '\t' + m + '\n')
            txt.close()
            print(r, m)
