texto = "CÓD 7000 - 1 | DATA CENTER | SERVIDOR VIRTUAL"

partes = texto.split("|")

for i, parte in enumerate(partes, start=1):
    print(i, "-", parte.strip())