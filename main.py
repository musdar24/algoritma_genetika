import random

# ==================================================
# DATABASE KAMUS BAHASA ENREKANG
# ==================================================

kamus = {
    "makan": "kumande",
    "minum": "ngiru",
    "rumah": "banua",
    "jalan": "lalan",
    "air": "wai",
    "api": "api",
    "kambing": "beke",
    "tangan": "lima",
    "kaki": "aje",
    "baik": "makassing"
}

# ==================================================
# VARIABEL GLOBAL
# ==================================================

target = ""
populasi = []
fitness = []
probabilitas = []
kumulatif = []
parent1 = ""
parent2 = ""
child1 = ""
child2 = ""

# ==================================================
# TAMPILKAN KAMUS
# ==================================================

def tampilkan_kamus():

    print("\n==============================================")
    print("           KAMUS BAHASA ENREKANG")
    print("==============================================")
    print("{:<5}{:<20}{:<20}".format(
        "No",
        "Indonesia",
        "Enrekang"))

    for i, (indo, daerah) in enumerate(kamus.items(), start=1):

        print("{:<5}{:<20}{:<20}".format(
            i,
            indo,
            daerah))

    print("==============================================")

# ==================================================
# CARI KATA
# ==================================================

def cari_kata():

    kata = input("\nMasukkan kata Indonesia : ").lower()

    if kata in kamus:

        print("\nHasil Pencarian")
        print("---------------------------")
        print("Indonesia :", kata)
        print("Enrekang  :", kamus[kata])

    else:

        print("\nKata tidak ditemukan.")

# ==================================================
# MEMBUAT POPULASI AWAL
# ==================================================

def buat_populasi(target, jumlah=5):

    huruf = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    data = []

    for i in range(jumlah):

        kromosom = ""

        for j in range(len(target)):

            kromosom += random.choice(huruf)

        data.append(kromosom)

    return data

# ==================================================
# TAMPILKAN POPULASI
# ==================================================

def tampilkan_populasi(populasi):

    print("\n==============================================")
    print("             POPULASI AWAL")
    print("==============================================")
    print("{:<10}{:<20}".format(
        "Individu",
        "Kromosom"))

    for i, kromosom in enumerate(populasi, start=1):

        print("{:<10}{:<20}".format(
            "I"+str(i),
            kromosom))

    print("==============================================")

# ==================================================
# MENU
# ==================================================

def menu():

    global target
    global populasi

    while True:

        print("\n==============================================")
        print("         KAMUS BAHASA ENREKANG")
        print("        ALGORITMA GENETIKA")
        print("==============================================")
        print("1. Tampilkan Kamus")
        print("2. Cari Kata")
        print("3. Jalankan Algoritma Genetika")
        print("4. Tampilkan Populasi")
        print("5. Hasil Fitness")
        print("6. Seleksi Roulette")
        print("7. Cross Over")
        print("8. Mutasi")
        print("9. Generasi Baru")
        print("10. Keluar")

        pilih = input("\nPilih Menu : ")

        if pilih == "1":

            tampilkan_kamus()

        elif pilih == "2":

            cari_kata()

        elif pilih == "3":

            target = input("\nMasukkan Target Kata : ").upper()

            populasi = buat_populasi(target)

            print("\nTarget :", target)
            print("Panjang Kromosom :", len(target))

            tampilkan_populasi(populasi)

        elif pilih == "4":

            if len(populasi) == 0:

                print("\nPopulasi belum dibuat.")

            else:

                tampilkan_populasi(populasi)

        elif pilih == "5":
             if len(populasi) == 0:
                  print("\nSilakan jalankan menu 3 terlebih dahulu.")
             else: 
                 fitness, total = hitung_fitness(populasi, target)

        elif pilih == "6":
             if len(populasi) == 0:
                 print("\nSilakan jalankan menu 3 terlebih dahulu.")
             else:
                 fitness, total = hitung_fitness(populasi, target)
                 probabilitas, kumulatif = hitung_probabilitas(
                     populasi,
                     fitness,
                     total
                 )


        elif pilih == "7":
            if len(populasi) == 0:
                print("\nJalankan menu 3 terlebih dahulu.")
            else:
                fitness, total = hitung_fitness(populasi, target)
                probabilitas, kumulatif = hitung_probabilitas(
                     populasi,
                     fitness,
                     total
                )
                parent1 = roulette_selection(populasi, kumulatif)
                parent2 = roulette_selection(populasi, kumulatif)

                child1, child2 = crossover(parent1, parent2)

        elif pilih == "8":

            print("\nMenu belum tersedia.")

        elif pilih == "9":

            print("\nMenu belum tersedia.")

        elif pilih == "10":

            print("\nProgram selesai.")
            break

        else:

            print("\nPilihan tidak tersedia.")


# ==================================================
# HITUNG FITNESS
# ==================================================

def hitung_fitness(populasi, target):

    fitness = []

    total_fitness = 0

    print("\n==============================================================")
    print("                    HASIL FITNESS")
    print("==============================================================")
    print("{:<10}{:<15}{:<15}{:<10}".format(
        "Individu",
        "Kromosom",
        "Huruf Benar",
        "Fitness"))

    print("--------------------------------------------------------------")

    for i, kromosom in enumerate(populasi):

        benar = 0

        for j in range(len(target)):

            if kromosom[j] == target[j]:

                benar += 1

        nilai = benar / len(target)

        fitness.append(nilai)

        total_fitness += nilai

        print("{:<10}{:<15}{:<15}{:<10.2f}".format(
            "I"+str(i+1),
            kromosom,
            benar,
            nilai))

    print("--------------------------------------------------------------")
    print("Total Fitness :", round(total_fitness,2))
    print("==============================================================")

    return fitness, total_fitness
# ==================================================
# PROBABILITAS ROULETTE
# ==================================================

def hitung_probabilitas(populasi, fitness, total_fitness):

    probabilitas = []
    kumulatif = []

    jumlah = 0

    print("\n==============================================================")
    print("              SELEKSI ROULETTE WHEEL")
    print("==============================================================")

    print("{:<10}{:<10}{:<15}{:<20}".format(
        "Individu",
        "Fitness",
        "Probabilitas",
        "Prob. Kumulatif"))

    print("--------------------------------------------------------------")

    for i in range(len(populasi)):

        if total_fitness == 0:

            p = 0

        else:

            p = fitness[i] / total_fitness

        probabilitas.append(p)

        jumlah += p

        kumulatif.append(jumlah)

        print("{:<10}{:<10.2f}{:<15.2f}{:<20.2f}".format(
            "I"+str(i+1),
            fitness[i],
            p,
            jumlah))

    print("==============================================================")

    return probabilitas, kumulatif
# ==================================================
# ROULETTE WHEEL SELECTION
# ==================================================

def roulette_selection(populasi, kumulatif):

    r = random.random()

    print("\n==============================================")
    print("         ROULETTE WHEEL SELECTION")
    print("==============================================")
    print("Bilangan Acak :", round(r, 4))

    for i in range(len(kumulatif)):

        if r <= kumulatif[i]:

            print("Parent Terpilih : I{} = {}".format(i+1, populasi[i]))
            print("==============================================")

            return populasi[i]

    return populasi[-1]
# ==================================================
# CROSS OVER
# ==================================================

def crossover(parent1, parent2):

    titik = len(parent1)//2

    child1 = parent1[:titik] + parent2[titik:]
    child2 = parent2[:titik] + parent1[titik:]

    print("\n==============================================")
    print("               CROSS OVER")
    print("==============================================")

    print("Parent 1 :", parent1)
    print("Parent 2 :", parent2)

    print("\nTitik Potong :", titik)

    print("\nChild 1 :", child1)
    print("Child 2 :", child2)

    return child1, child2
# ==================================================
# PROGRAM UTAMA
# ==================================================

menu()