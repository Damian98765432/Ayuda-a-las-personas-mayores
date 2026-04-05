cosas_nuevas = {"CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",}

palabra = input("Pon la palabra q no entiendas")
if palabra in cosas_nuevas.keys():
    print(cosas_nuevas[palabra])
    
else:
    print("no existe esa palabra")
