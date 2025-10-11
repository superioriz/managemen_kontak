# Program Manajemen Kontak

class Kontak:
    def __init__(self):
        self.kontak = []

    def melihat_kontak(self):
        # melihat semua kontak
        if self.kontak:
            print("\nDaftar Kontak:")
            for num, item in enumerate(self.kontak, start=1):
                print(f'{num}. {item["nama"]} ({item["HP"]}, {item["email"]})')
            return True
        else:
            print("Kontak masih kosong.")
            return False

    def menambah_kontak(self):
        # menambahkan kontak
        print("\n=== Tambah Kontak Baru ===")
        nama = input("Masukkan nama kontak: ")
        HP = input("Masukkan nomor HP: ")
        email = input("Masukkan email: ")
        kontak_baru = {'nama': nama, 'HP': HP, 'email': email}
        self.kontak.append(kontak_baru)
        print("Kontak baru berhasil ditambahkan.")

    def menghapus_kontak(self):
        # menghapus kontak
        if not self.melihat_kontak():
            return

        try:
            i_hapus = int(input("Masukkan nomor kontak yang akan dihapus: "))
            if 1 <= i_hapus <= len(self.kontak):
                del self.kontak[i_hapus - 1]
                print("Kontak berhasil dihapus.")
            else:
                print("Nomor kontak tidak valid.")
        except ValueError:
            print("Input harus berupa angka.")


# Membuat dua daftar kontak berbeda (contoh)
kontak_kantor = Kontak()
kontak_keluarga = Kontak()

# Menu utama
while True:
    print("\n=== Menu Kontak ===")
    print("1. Melihat semua kontak")
    print("2. Menambahkan kontak baru")
    print("3. Menghapus kontak")
    print("4. Keluar dari program")

    pilihan = input("Masukkan pilihan menu (1-4): ")

    if pilihan == '1':
        kontak_keluarga.melihat_kontak()
    elif pilihan == '2':
        kontak_keluarga.menambah_kontak()
    elif pilihan == '3':
        kontak_keluarga.menghapus_kontak()
    elif pilihan == '4':
        print("Keluar dari program kontak...")
        break
    else:
        print("Pilihan tidak valid, silakan coba lagi.")
