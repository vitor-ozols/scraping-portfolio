import fitz

def to_html(filepath: str):
    doc = fitz.open(filepath)
    for i, page in enumerate(doc):
        text = page.getText("html")
        with open('html/' + f"pymupdf-page-{i}.html", "w") as fp:
            fp.write(text)
    doc.close()

def imaaages(filepath: str):
    doc = filepath
    for i in range(len(doc)):
        for img in doc.getPageImageList(i):
            xref = img[0]
            pix = fitz.Pixmap(doc, xref)
            if pix.n < 5:  # this is GRAY or RGB
                pix.writePNG("p%s-%s.png" % (i, xref))
            else:  # CMYK: convert to RGB first
                pix1 = fitz.Pixmap(fitz.csRGB, pix)
                pix1.writePNG("p%s-%s.png" % (i, xref))
                pix1 = None
            pix = None

path = r'D:\Python\GTS\PDF\LISTA\0000000000 - PL GREENSYSTEM.pdf'

to_html(path)
#imaaages(path)
