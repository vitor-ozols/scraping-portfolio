from PyPDF2 import PdfFileMerger
import glob

join = glob.glob(r'D:\Documentos\Fatec\*')
certif = r'D:\Documentos\historico.pdf'

a = 0
for j in join:
    a = a + 1
    lista = [j, certif]
    merger = PdfFileMerger()
    for pdf in lista:
        merger.append(pdf)

    names = j.split('\\')
    for name in names:
        if name.find('.pdf') >- 1:
            break

    merger.write(r'D:\Documentos\Tratado' + '\\' + name)
    merger.close()
