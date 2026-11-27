import json
import pandas as pd

a = ""
a = pd.read_json('app.json')
l1 = a['url'].tolist()
l2 = a['data'].tolist()

for ll1, ll2 in zip(l1,l2):
    teste = ""
    j = json.loads(ll2)
    j = j['data']
    for r in j:
        with open('jssssson.txt','a', encoding='utf-8') as txt:
            txt.write(ll1 + '\t' + str(r) + '\n')
            txt.close()
