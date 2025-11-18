# tebak angka

# import random dan os dan time
# buat variabel isinya random dari 1 sampai 10
# looping dimulai
# buat variale input integer tebak
# jika tebak dibawah var random maka
# outputnya tebakan terlalu rendah
# jika tebak diatas var random maka
# outputnya tebakan terlalu tinggi
# jika tebak sama dengan var random maka
# outputnya tertebak! angkanya var random
# setelah tertebak patahkan loopingnya

# === Contoh ===
# import random
# import os
# import time

# # generate angka random 1-10
# angka_random = random.randint(1, 10)

# # mulai looping
# while True:
#     # input tebakan dari user
#     tebak = int(input("Tebak angka (1-10): "))

#     # cek kondisi
#     if tebak < angka_random:
#         print("Tebakan terlalu rendah!")
#     elif tebak > angka_random:
#         print("Tebakan terlalu tinggi!")
#     else:
#         print(f"Tertebak! Angkanya adalah {angka_random}")
#         break  # hentikan looping

import random
import os
import time

angka_rahasia = random.randint(1, 10)
tebakan = None

while tebakan != angka_rahasia:
    try:
        tebakan = int(input("Tebak angka 1 sampai 10: "))

        if tebakan < angka_rahasia:
            print("Terlalu rendah!")
        elif tebakan > angka_rahasia:
            print("Terlalu tinggi!")
        else:
            print(f"Tepat! Angkanya adalah {angka_rahasia}")

    except ValueError:
        print("Seriusss? Yang bener aja! Input angka lawak")

    time.sleep(2)
    os.system("cls")  

    
    
    
