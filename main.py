import json
print("================================")
print("      STUDENT GRADE TRACKER")
print("================================")
try:
    with open("data_siswa.json", "r") as file:
        data_siswa = json.load(file)
except FileNotFoundError:
    data_siswa = []


def simpan_data():
    with open("data_siswa.json", "w") as file:
        json.dump(data_siswa, file, indent=4)
   

while True:
    print("\n1. Tambah Data Siswa")
    print("2. Lihat Data Siswa")
    print("3. Hitung Rata-rata Nilai Siswa")
    print("4. Cari Siswa")
    print("5. Keluar")

    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "1":
        nama = input("Masukkan nama siswa: ")
        nilai = float(input("Masukkan nilai siswa: "))
        if nilai < 0 or nilai > 100:
            print("Nilai harus antara 0 hingga 100.")
            continue

        siswa = {
            "nama": nama,
            "nilai": nilai
        }

        data_siswa.append(siswa)
        simpan_data()
        print("Data siswa berhasil ditambahkan!")

    elif pilihan == "2":
        print("\n=== DATA SISWA ===")

        if len(data_siswa) == 0:
            print("Belum ada data siswa.")
        else:
            for siswa in data_siswa:
                print("Nama:", siswa["nama"])
                print("Nilai:", siswa["nilai"])
                nilai = siswa["nilai"]

                if nilai >= 90:
                    katagori = "A"
                elif nilai >= 80:
                    katagori = "B"
                elif nilai >= 70:
                    katagori = "C"
                else:
                    katagori = "D"
                print("Kategori:", katagori)
                print("--------------------")

    elif pilihan == "3":
        if len(data_siswa) == 0:
            print("Belum ada data siswa.")
        else:
            total_nilai = sum(siswa["nilai"] for siswa in data_siswa)
            rata_rata = total_nilai / len(data_siswa)
            print(f"Rata-rata nilai siswa: {rata_rata}")

    elif pilihan == "4":
        nama_cari = input("Masukkan nama siswa yang ingin dicari: ")
        siswa_ditemukan = False
        for siswa in data_siswa:
            if siswa["nama"].lower() == nama_cari.lower():
                print("Data Siswa Ditemukan:")
                print("Nama:", siswa["nama"])
                print("Nilai:", siswa["nilai"])
                nilai = siswa["nilai"]

                if nilai >= 90:
                    katagori = "A"
                elif nilai >= 80:
                    katagori = "B"
                elif nilai >= 70:
                    katagori = "C"
                else:
                    katagori = "D"
                print("Kategori:", katagori)
                print("--------------------")
                siswa_ditemukan = True
                break
        if not siswa_ditemukan:
            print("Siswa tidak ditemukan.")

    elif pilihan == "5":
        print("Program selesai!")
        break

    else:
        print("Pilihan tidak valid!")
