import csv, glob
import pandas as pd

path = r'D:\Projetos\Rech\Fleet\Planilhas' + '\\'

files = glob.glob('D:/Projetos/Rech/Fleet/Planilhas/*')
for file in files:
    df_app = pd.read_excel(file)
    df_file = pd.DataFrame({'file': [file]})
    df_temp = pd.concat([df_file, df_app])
    df_temp['file'] = df_file['file'].fillna(method="ffill")
    df_temp.to_csv("applications_fleet.csv", mode='a', sep='\t', header=False)
