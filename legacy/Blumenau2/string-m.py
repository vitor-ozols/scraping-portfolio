import pandas as pd

bl = pd.read_json('bl.json')
bl_names = bl["name"].tolist()

codes = open('codes.txt').read().split('\n')

for code in codes:
    for name in bl_names:
        if code in name:
            print(code + '\t' + name)
            break
