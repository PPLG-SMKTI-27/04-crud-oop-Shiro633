# --- Class Buku ---
class Buku:
    def __init__(self, isbn, judul, pengarang, jumlah, terpinjam=0):
        self.isbn = isbn
        self.judul = judul
        self.pengarang = pengarang
        self.jumlah = jumlah
        self.terpinjam = terpinjam

    def __str__(self):
        return f"{self.isbn:<15} {self.judul:<45} {self.pengarang:<25} {self.jumlah:<6} {self.terpinjam:<9}"


# --- Class Record / Peminjaman ---
class Record:
    def __init__(self, isbn, status, tanggal_pinjam, tanggal_kembali=""):
        self.isbn = isbn
        self.status = status
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = tanggal_kembali

    def __str__(self):
        return f"{self.isbn:<15} {self.status:<10} {self.tanggal_pinjam:<15} {self.tanggal_kembali or '-':<15}"


# --- Data Awal ---
books = [
    Buku("9786237121144", "Kumpulan Solusi Pemrograman Python", "Budi Raharjo", 6, 0),
    Buku("9786231800718", "Dasar-Dasar PPLG Vol. 2", "Okta Purnawirawan", 15, 0),
    Buku("9786026163905", "Rupture : Eternal End", "Aditya Nurkhalid Indrawan", 20, 19),
    Buku("9786022912828", "Animal Farm", "George Orwell", 4, 0),
]

records = [
    Record("9786022912828", "Selesai", "2025-03-21", "2025-03-28"),
    Record("9786026163905", "Belum", "2025-07-22", ""),
]


# --- Fungsi ---
def tampilkan_data():
    print("DAFTAR BUKU")
    print(f"{'No':<3} {'ISBN':<15} {'Judul':<45} {'Pengarang':<25} {'Jumlah':<6} {'Terpinjam':<9}")
    for i, book in enumerate(books, start=1):
        print(f"{i:<3} {book}")


def tambah_data():
    print("Menambahkan Buku")
    isbn = input("ISBN : ")
    judul = input("Judul Buku : ")
    pengarang = input("Pengarang Buku : ")
    jumlah = int(input("Jumlah Buku : "))
    terpinjam = int(input("Terpinjam : "))
    books.append(Buku(isbn, judul, pengarang, jumlah, terpinjam))
    print("Data berhasil ditambahkan!\n")


def edit_data():
    tampilkan_data()
    try:
        index = int(input("Pilih nomor buku yang ingin diedit: ")) - 1
        if 0 <= index < len(books):
            book = books[index]
            print("Tinggalkan kosong jika tidak ingin mengubah.")
            isbn = input(f"ISBN buku ({book.isbn}): ") or book.isbn
            judul = input(f"Judul buku ({book.judul}): ") or book.judul
            pengarang = input(f"Pengarang buku ({book.pengarang}): ") or book.pengarang
            jumlah = input(f"Jumlah buku ({book.jumlah}): ")
            terpinjam = input(f"Buku Terpinjam ({book.terpinjam}): ")

            book.isbn = isbn
            book.judul = judul
            book.pengarang = pengarang
            book.jumlah = int(jumlah) if jumlah else book.jumlah
            book.terpinjam = int(terpinjam) if terpinjam else book.terpinjam
            print("Buku berhasil diubah!\n")
        else:
            print("Nomor tidak valid.\n")
    except ValueError:
        print("Input tidak valid.\n")


def hapus_data():
    tampilkan_data()
    try:
        index = int(input("Pilih nomor buku yang ingin dihapus: ")) - 1
        if 0 <= index < len(books):
            deleted = books.pop(index)
            print(f"Buku '{deleted.judul}' berhasil dihapus.\n")
        else:
            print("Nomor tidak valid.\n")
    except ValueError:
        print("Input tidak valid.\n")


def tampilkan_peminjaman():
    print("DAFTAR PEMINJAMAN")
    print(f"{'No':<3} {'ISBN':<15} {'Status':<10} {'Tanggal Pinjam':<15} {'Tanggal Kembali':<15}")
    for i, record in enumerate(records, start=1):
        print(f"{i:<3} {record}")
    print()


def tampilkan_belum():
    print("DAFTAR PEMINJAMAN YANG BELUM DIKEMBALIKAN")
    print(f"{'No':<3} {'ISBN':<15} {'Tanggal Pinjam':<15}")
    found = False
    for i, record in enumerate(records, start=1):
        if record.status.lower() == "belum":
            found = True
            print(f"{i:<3} {record.isbn:<15} {record.tanggal_pinjam:<15}")
    if not found:
        print("Semua buku telah dikembalikan.")
    print()


def peminjaman():
    isbn = input("Masukkan ISBN buku yang ingin dipinjam: ")
    tanggal_pinjam = input("Masukkan tanggal pinjam (YYYY-MM-DD): ")

    for book in books:
        if book.isbn == isbn:
            if book.terpinjam < book.jumlah:
                book.terpinjam += 1
                records.append(Record(isbn, "Belum", tanggal_pinjam, ""))
                print("Peminjaman berhasil dicatat.\n")
                return
            else:
                print("Semua salinan buku sudah dipinjam.\n")
                return
    print("ISBN buku tidak ditemukan.\n")


def pengembalian():
    isbn = input("Masukkan ISBN buku yang dikembalikan: ")
    tanggal_kembali = input("Masukkan tanggal kembali (YYYY-MM-DD): ")

    for record in records:
        if record.isbn == isbn and record.status.lower() == "belum":
            record.status = "Selesai"
            record.tanggal_kembali = tanggal_kembali

            for book in books:
                if book.isbn == isbn:
                    book.terpinjam -= 1
                    print("Pengembalian berhasil dicatat.\n")
                    return
    print("Peminjaman yang cocok tidak ditemukan atau sudah dikembalikan.\n")


# --- Menu Utama ---
while True:
    print("---=== MENU ===---")
    print("[1] Tampilkan Data")
    print("[2] Tambah Data")
    print("[3] Edit Data")
    print("[4] Hapus Data")
    print("------------------")
    print("[5] Tampilkan Semua Peminjaman")
    print("[6] Tampilkan Peminjaman Belum Kembali")
    print("[7] Peminjaman")
    print("[8] Pengembalian")
    print("[X] Keluar")
    menu = input("Masukkan pilihan menu (1-8 atau X): ").upper()

    match menu:
        case "1":
            tampilkan_data()
        case "2":
            tambah_data()
        case "3":
            edit_data()
        case "4":
            hapus_data()
        case "5":
            tampilkan_peminjaman()
        case "6":
            tampilkan_belum()
        case "7":
            peminjaman()
        case "8":
            pengembalian()
        case "X":
            print("Terima kasih! Keluar dari program.")
            break
        case _:
            print("Pilihan tidak tersedia.\n")
