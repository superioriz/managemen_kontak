# Program Manajemen Kontak

def melihat_kontak():
    # melihat semua kontak
    if kontak:
        for num, item in enumerate(kontak, start=1):
            print(f'{num}. {item["nama"]} ({item["HP"]}, {item["email"]})')
        return True
    else:
        print("Kontak masih kosong")
        return False

def menambah_kontak():
    # menambahkan kontak
    nama = input("Masukkan nama kontak yang baru: ")
    HP = input("Masukkan nomor hp kontak yang baru: ")
    email = input("Masukkan email kontak yang baru: ")
    kontak_baru = {'nama': nama, 'HP': HP, 'email': email}
    kontak.append(kontak_baru)
    print("Kontak baru berhasil ditambahkan")

def menghapus_kontak():
    # menghapus kontak
    if not melihat_kontak():
        return
    try:
        i_hapus = int(input("Masukkan nomor kontak yang akan dihapus: "))
        if 1 <= i_hapus <= len(kontak):
            del kontak[i_hapus - 1]
            print("Kontak berhasil dihapus")
        else:
            print("Nomor kontak tidak valid")
    except ValueError:
        print("Input harus berupa angka")

# Data awal
kontak1 = {'nama': "Andi", 'HP': '109989303', 'email': 'Andi@python.com'}
kontak2 = {'nama': "Ani", 'HP': '933953335', 'email': 'Ani@python.com'}
kontak = [kontak1, kontak2]

# Menu utama
while True:
    print("\nMenu Kontak")
    print("1. Melihat semua kontak")
    print("2. Menambahkan kontak baru")
    print("3. Menghapus kontak")
    print("4. Keluar dari kontak")

    pilihan = input("Masukkan pilihan menu kontak (1,2,3 atau 4): ")

    if pilihan == '1':
        melihat_kontak()
    elif pilihan == '2':
        menambah_kontak()
    elif pilihan == '3':
        menghapus_kontak()
    elif pilihan == '4':
        print("Keluar dari program kontak...")
        break
    else:
        print("Anda memasukkan pilihan yang salah")
