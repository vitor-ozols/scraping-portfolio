from fuzzywuzzy import fuzz

def Limpar(Variavel):
    Lista_Delimitadores = [".",",",":",";","-","_","|","\\","/","+"," "]
    for i in Lista_Delimitadores:
        Variavel = Variavel.replace(i,"")
    return Variavel

def Orto(Variavel):
    Variavel = Variavel.replace("Á","A").replace("À","A").replace("Ã","A").replace("Â","A").replace("Ä","A").replace("È","E").replace("É","E").replace("Ê","E").replace("Ë","E").replace("Í","I").replace("Ì","I").replace("Î","I").replace("Ï","I").replace("Ú","U").replace("Ù","U").replace("Û","U").replace("Ü","U").replace("Ó","O").replace("Ò","O").replace("Õ","O").replace("Ô","O").replace("Ö","O")
    return Variavel

de = open('rech.txt', encoding='utf-8').read().split('\n')
codes = open('sabo.txt', encoding='utf-8').read().split('\n')

for d in de:
    d_ = Limpar(Orto(d))

    notas = dict()

    for c in codes:
        c_ = Limpar(Orto(c))
        nota = fuzz.ratio(c_, d_)

        notas[c] = nota

        if c_.find(d_) > -1:
            print('maching:' + '\t' + d +'\t'+ c)
            c = True
            break
    if c:
        pass
    else:
        print("nota maxima: " + '\t' + d + '\t' + max(notas, key=notas.get) + '\t' + str(max(notas.values())))
        coisa = 0
