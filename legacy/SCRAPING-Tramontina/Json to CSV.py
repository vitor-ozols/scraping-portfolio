import pandas as pd

pdObj = pd.read_json('C:\\Users\\example-user\\PycharmProjects\\Scrapping_Tramontina\\tramontina\\REPLACE_IDENTIFIER.json')
csvData = pdObj.to_csv('REPLACE_IDENTIFIER.csv',index=False, header=False, sep='\t')
print('ok')
