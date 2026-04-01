#MAS daugiakanalis su eile
import math

lba = 1.0 # kas kiek laiko ateina pirkejai
miu = 1/3 # kiek pirkeju yra aptarnaujama per minute
m = 4 # toleruojama eile
q1 = 90
q2 = 100

# ieskom kiek reikia n, t.y. kasininkiu

print("n\tq\t\tpats")

stop = False

for n in range (1, 16):
    alfa = lba / miu
    gamma = alfa / n

    #Tikimybe, kad visi aptarnavimo kanalai laisvi
    if abs(gamma == 1):
        sum = 0
        for k in range (n +1):
            sum += alfa**k / math.factorial(k)
            P0_atvirkstinis = sum + (m * alfa**n) / math.factorial(n)


    else:
        sum1 = 0
        for k in range (n + 1):
            sum1 += alfa**k / math.factorial(k)

        sum2 = 0
        for k in range (n + 1, n + m + 1):
            sum2 += alfa**k / (math.factorial(n) * n**(k - n))
            P0_atvirkstinis = sum1 + sum2

    P0 = 1 / P0_atvirkstinis

    #Atmetimo tikimybe (visi n kanalu uzimti ir eileje jau laukia m paraisku
    Pats = (alfa**(n + m) / (n**m * math.factorial(n))) * P0

    #Vidutinis aptarnavimo %
    q = 1 - Pats

    print(f"{n}\t{q:0.10f}\t{Pats:0.10f}")

    if q >= 0.9 and stop == False:
        N_kai_90 = n
        stop = True

    if abs (q - 1.0) < 1e-9:
        N_kai_100 = n
        break

print(f"\nKad būtų aptarnauta ne mažiau nei 90% pirkėjų, reikia {N_kai_90} kasininkių.")
print(f"\nKad būtų aptarnauta 100% pirkėjų, reikia {N_kai_100} kasininkių.")


