import pandas as pd

# tabelas recebe uma lista de tabelas da página
tabelas = pd.read_html('https://www.valor.com.br/valor1000/2019/ranking1000maiores')

# tabela_completa é a junção das colunas da tabela numero 0 e 1
tabela_completa = tabelas[0].join(tabelas[1])

# Aqui salva a tabela em excel
tabela_completa.to_excel('teste.xlsx')
