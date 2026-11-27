import os
from zipfile import ZipFile
from os.path import basename
import uuid
import string
import random

#Criação das estruturas de pastas dos arquivos .txt e .zip
pasta_txt = str(os.getcwd())+"\\Arquivos Txt\\"
pasta_zip = str(os.getcwd())+"\\Arquivos Zip\\"
try:
    os.mkdir(pasta_txt)
    os.mkdir(pasta_zip)
except:
    pass

#Criar 100 arquivos de texto de 4KB com nomes e conteúdos aleatórios
print("\nEtapa 1 - Criar arquivos de texto")
contador = 1
while contador < 101:
    with open(pasta_txt+str(uuid.uuid4())+".txt","w") as txt:
        conteudo = ''.join(random.choices(string.ascii_letters + string.digits, k=4096))
        txt.write(conteudo)
    contador += 1
print("Etapa 1 concluída!")
next = input("\nPressione Enter para seguir para a Etapa 2 - Renomear arquivos de texto")

#Renomear os arquivos de texto de 001 a 100
nome = 1
for file in os.listdir(str(pasta_txt)):
    origem = pasta_txt+str(file)
    destino = pasta_txt+str(nome).zfill(3)+".txt"
    os.rename(origem,destino)
    nome += 1
print("Etapa 2 concluída!")
next = input("\nPressione Enter para seguir para a Etapa 3 - Compactar arquivos de texto")

#Criar 10 arquivos .zip contendo 10 arquivos .txt cada
arquivo = 1
for file in os.listdir(str(pasta_txt)):
    with ZipFile(pasta_zip + "Arquivo_" + str(arquivo).zfill(3) + ".zip", "a") as zip:
        zip.write(pasta_txt+str(file),basename(pasta_txt+str(file)))
        count = len(zip.infolist())
        if count == 10:
            arquivo += 1
print("Etapa 3 concluída!")
next = input("\nPressione Enter para seguir para a Etapa Final - Excluir arquivos de texto originais")

#Deletar arquivos originais
for filename in os.listdir(str(pasta_txt)):
    os.remove(str(pasta_txt)+str(filename))
print("Etapa Final concluída!")
