codes = open('list.txt', encoding='utf-8').read().split('\n')
text = open('katalog_voss_stecksystem_230.txt', encoding='utf-8').read().replace(" ","")
for code in codes:
    if code in text:
        print(code)
