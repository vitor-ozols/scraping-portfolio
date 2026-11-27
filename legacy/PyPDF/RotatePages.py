from PyPDF2 import PdfFileReader, PdfFileWriter


pdf = r'C:\Users\example-user\Desktop\Rech\PEER2.pdf'

pdf_reader = PdfFileReader(str(pdf))
pdf_writer = PdfFileWriter()

#ranges = list(range(11,20)) + list(range(72,83))
ranges = list()
blackList = list(range(0,11)) + list(range(122,154)) + [34] + [85] + [104] + [117]

for n in range(pdf_reader.getNumPages()):
    page = pdf_reader.getPage(n)
    if n in ranges and n not in blackList:
        page.rotateClockwise(90)
        pdf_writer.addPage(page)
        with open("ugly_rotated2.pdf", mode="wb") as output_file:
            pdf_writer.write(output_file)
    elif n in blackList:
        pass
    else:
        pdf_writer.addPage(page)
        with open("ugly_rotated2.pdf", mode="wb") as output_file:
            pdf_writer.write(output_file)
