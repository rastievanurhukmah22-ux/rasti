while True:
    print("\n=== NIM Ganjil ===")
    print("1. A pangkat B")
    print("2. Hitung deret")
    print("0. Keluar")
    
    pilih = int(input("Masukkan : "))

    if pilih == 1:
        a = int(input("Masukkan suatu bilangan bulat : "))
        b = int(input("Masukkan pangkat yang diinginkan : "))

        for i in range(1, b + 1):
            print(f"hasil {a} pangkat {i} adalah {a**i}")

    elif pilih == 2:
        n = int(input("Masukkan jumlah N : "))
        hasil = 0

        for i in range(1, n + 1):
            hasil += 1 / (i + 1)

        print(hasil)

    elif pilih == 0:
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak tersedia!")