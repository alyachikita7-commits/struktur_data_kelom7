from datetime import datetime


def garis(judul):
    print("\n" + "=" * 55)
    print(judul)
    print("=" * 55)


def lapor(hasil):
    berhasil, pesan = hasil
    print(("[OK]    " if berhasil else "[GAGAL] ") + pesan)


def jeda():
    input("\nTekan Enter untuk lanjut...")


def baca_teks(pesan):
    while True:
        teks = input(pesan).strip()
        if teks:
            return teks
        print("Input tidak boleh kosong")


def baca_id(pesan):
    while True:
        teks = input(pesan).strip().upper()
        if teks and " " not in teks:
            return teks
        print("ID tidak boleh kosong dan tidak boleh ada spasi")


def baca_angka(pesan, minimum=None, bawaan=None):
    while True:
        teks = input(pesan).strip()
        if teks == "" and bawaan is not None:
            return bawaan
        try:
            angka = int(teks)
        except ValueError:
            print("Masukkan angka bulat")
            continue
        if minimum is not None and angka < minimum:
            print(f"Angka minimal {minimum}")
            continue
        return angka


def baca_pilihan(pesan, jumlah_menu):
    while True:
        angka = baca_angka(pesan)
        if 0 <= angka <= jumlah_menu:
            return angka
        print(f"Pilihan harus antara 0 sampai {jumlah_menu}")


def baca_tanggal(pesan):
    while True:
        teks = input(pesan).strip()
        if teks == "":
            return None
        try:
            datetime.strptime(teks, "%Y-%m-%d")
            return teks
        except ValueError:
            print("Format tanggal harus YYYY-MM-DD, contoh 2026-11-12")


def baca_ya_tidak(pesan):
    while True:
        jawaban = input(pesan + " (y/t): ").strip().lower()
        if jawaban in ("y", "t"):
            return jawaban == "y"
        print("Jawab dengan y atau t")
