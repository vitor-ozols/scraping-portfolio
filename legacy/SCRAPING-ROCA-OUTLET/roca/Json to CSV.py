import pandas as pd

pdObj = pd.read_json('scraping_v2.json')
csvData = pdObj.to_csv('scraping_v2.csv',index=False, header=False, sep='\t')
print('ok')
