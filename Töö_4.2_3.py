import random
mangijad = ["Mängija", "Robot"]
punktid = [0, 0]
robotid = [False, True]
random.shuffle(mangijad)
for i, nimi in enumerate(mangijad):
    print(f"\n--- Käik: {nimi} ---")
    while True:
        if robotid[i]:
            valik = "v" if punktid[i] < 17 else "l"
            print(f"Robot valib: {valik} (hetkel {punktid[i]} punkti)")
        else:
            valik = input(f"Sul on {punktid[i]} punkti. Viskan veel (v) või lõpetan (l)? ").lower()
        if valik == "l":
            print(f"{nimi} lõpetas käigu {punktid[i]} punktiga.")
            break 
        if valik == "v":
            vise = random.randint(1, 6) 
            punktid[i] += vise 
            print(f"Viskasid {vise}. Kokku nüüd: {punktid[i]} punkti.")
            if punktid[i] > 21:
                print(f"{nimi} sai üle 21 ja kaotas kohe!")
                break 
        else:
            print("Kirjuta 'v' (viskan veel) või 'l' (lõpetan).")
print("\n=== LÕPPTULEMUSED ===")
for nimi, p in zip(mangijad, punktid):
    print(f"{nimi}: {p} punkti")
sobivad = [p for p in punktid if p <= 21]
if sobivad:
    parim = max(sobivad)
    voitjad = [n for n, p in zip(mangijad, punktid) if p == parim]
    print("Võitja:", ", ".join(voitjad), f"({parim} punkti)")
else:
    print("Võitjat ei ole – kõik said üle 21 punkti.")
