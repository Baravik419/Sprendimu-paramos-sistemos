#MAS daugiakanalis be eiles
import math

lba = 120 # automobiliu kas valanda
miu = 10 # aptarnautu automobiliu kas valanda

# ieskom kiek lieka neaptarnautu ferrariuku, kai veikia 1, 2, 3 ir 4 koloneles
# ieskom kiek reikia, kad butu aptarnauti 90% atvykusiu ferrariuku

alfa = lba / miu

N_kai_90 = 0

print("n\tP0\t\t\tPats\t\tq\t\t\tN\t\t\tNeaptarnauta")

for n in range (1, 20):
    #P0
    sum = 0
    for k in range (n + 1):
        sum += (alfa**k) / math.factorial(k)
    P0 = 1 / sum

    # Tikimybe, kad neaptarnaus
    Pats = ((alfa**n) / math.factorial(n)) * P0

    # Santykine aptarnavimo geba
    q = 1 - Pats

    # Absoliuti aptarnavimo geba
    N = lba * q

    # Tai kiek lieka neaptarnautu kas valanda
    neaptarnauta = lba * Pats

    # a uzduotis
    if n <= 16:
        print(f"{n}\t{P0:0.6f}\t{Pats:0.6f}\t{q:0.6f}\t{N:0.2f}\t\t{neaptarnauta:0.2f}")

    # b uzduotis
    if q >= 0.90:
        N_kai_90 = n
        break

print(f"\nKad būtų aptarnauta ne mažiau nei 90% pirkėjų, reikia {N_kai_90} kolonėlių.")
