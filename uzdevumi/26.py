"""Lote Rūta Rieksta, 02.12.2026, uzvarēt"""
vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))

#Formula aprēķina rezultatīvo punktu skaitu duelī
rezultats = (speks ** 2) * veiksme // 2

print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")

