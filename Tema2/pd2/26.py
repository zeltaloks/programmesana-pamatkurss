# RENARDS PUCKA 17.11.2026 speles merkis ir mani izglitot programmesana un palidzet man nopelnit atzimi

vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Ievadi spēku: "))
veiksme = float(input("Ievadi veiksmi: "))


rezultats = (speks ** 2) * veiksme # Aprekina duela punktus, speku kapinot kvadrata un reizinot ar veiksmes koeficientu
print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")
