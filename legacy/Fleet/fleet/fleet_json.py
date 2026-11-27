import json

listas = json.loads(open(r'D:\Python\Fleet\fleet\fleet.json').read())

for lista in listas:
    manufacturer = lista['manufacturer']
    name = lista['name']
    image = lista['image']
    tables = str(lista['tables']).replace(' | ',"\t")
    print(tables)
    try:
        toWrite = str(manufacturer + '\t' + name + '\t' + image + '\t' + tables + '\n').encode('utf-8').decode('utf-8')
    except:
        continue

    with open ('txt.txt','a', encoding='utf-8') as txt:
        txt.write(manufacturer + '\t' + name + '\t' + image + '\t' + tables + '\n')
        txt.close()
