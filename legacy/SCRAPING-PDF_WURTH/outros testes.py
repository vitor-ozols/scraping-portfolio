from PyPDF2 import PdfFileReader

#pdf = r'C:\Users\example-user\Desktop\Wurth\Cadastro\DEMANDA NOVA  WURTH - 4\Imagens\12.08.0044_ISOLASTIC LAJES\12.08.0044.pdf'
pdf = 'CATÁLOGO COMPLETO_bx.pdf'

leitor = PdfFileReader(open(pdf, 'rb'))
paginas = leitor.getNumPages()

for r in range(0, paginas):
    p = leitor.getPage(r)
    t = p.extractText()
    print(t)
