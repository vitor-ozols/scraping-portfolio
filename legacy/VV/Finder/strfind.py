de = open('de.txt', encoding='utf-8').read().split('\n')
codes = open('codes.txt', encoding='utf-8').read().split('\n')

for d in de:
    for c in codes:
        if d in c:
            print(d + '\t' + c)
            break
