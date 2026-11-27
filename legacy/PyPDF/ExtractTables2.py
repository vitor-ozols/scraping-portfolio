import pandas as pd
import tabula
from tabulate import tabulate

file = "ugly_rotated.pdf"
df = pd.DataFrame(tabula.read_pdf(file, pages = '12', multiple_tables = True))
print(tabulate(df, headers='keys', tablefmt="pipe"))
