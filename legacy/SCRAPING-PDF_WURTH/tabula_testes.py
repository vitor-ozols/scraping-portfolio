from tabula import read_pdf

i = 'CATÁLOGO COMPLETO_bx.pdf'

a = read_pdf(i, encoding="ISO-8859-1", stream=True, guess=False)

coisa = 1
