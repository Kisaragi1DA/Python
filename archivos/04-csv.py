import csv
import os

# escribir

# with open("archivos/archivos.csv", "w") as archivo:
#     writer = csv.writer(archivo)
#     writer.writerow(["twit_id", "user_id", "text"])
#     writer.writerow([1000, 1, "este es un twit"])
#     writer.writerow([1001, 2, "otro twit"])


# leer

# with open("archivos/archivos.csv", "r") as archivo:
#     reader = csv.reader(archivo)
#     print(list(reader))
#     archivo.seek(0)
#     for linea in reader:
#         print(linea)


# actualizar csv

with open("archivos/archivos.csv", "r") as r, open("archivos/archivos_temp.csv", "w") as w:
    reader = csv.reader(r)
    writer = csv.writer(w)
    for linea in reader:
        if not linea:
            continue
        if linea[0] == "1000":
            writer.writerow([1000, 1, "texto modificado"])
        else:
            writer.writerow(linea)

os.remove("archivos/archivos.csv")
os.rename("archivos/archivos_temp.csv", "archivos/archivos.csv")
