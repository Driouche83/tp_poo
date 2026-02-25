from file1 import professeur
import json

with open("profabdelhadi_ essalhi.json", mode="r" , encoding="utf8") as f:
    data=json.load(f)
    # Handle both single object and list of objects
    lista = data if isinstance(data, list) else [data]
listprof=[]
for dictp in lista:
    listprof.append(professeur.fromdict(dictp))


print("nombre de profs :" , len(lista))
print(f"le professeur 1 est : {listprof[0].nom} habite a {listprof[0].adresse}")