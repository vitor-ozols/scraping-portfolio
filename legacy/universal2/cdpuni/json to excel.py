import pandas

planilha = pandas.read_json("C:\\Users\\example-user\\Documents\\Igbot\\cdpuni\\cdpuni\\universal.json")
planilha.to_excel("universal.xlsx")
