import csv
import os
import random

from entitas.penerima import Penerima
from entitas.bantuan import Bantuan
from entitas.distribusi import Distribusi
from entitas.relawan import Relawan
from entitas.posko import Posko
from struktur_data.array_dinamis import ArrayDinamis

FOLDER_DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data_uji")

NAMA_DEPAN = ["Budi", "Siti", "Andi", "Rina", "Joko", "Dewi", "Agus", "Sari", "Eko", "Wati",
              "Hasan", "Lestari", "Rudi", "Maya", "Dedi", "Fitri", "Bayu", "Nur", "Iwan", "Putri"]
NAMA_BELAKANG = ["Santoso", "Wijaya", "Pratama", "Lubis", "Siregar", "Hidayat", "Nasution",
                 "Rahman", "Saputra", "Utami", "Hakim", "Fauzi", "Kurniawan", "Maulana", "Yusuf"]
LOKASI = ["Desa Sukamaju", "Desa Harapan", "Desa Makmur", "Desa Lestari", "Desa Mekarsari",
          "Desa Tirta Jaya", "Desa Karya Baru", "Desa Sinar Pagi", "Desa Bukit Indah", "Desa Teluk Damai"]
JENIS_BANTUAN = [("Beras", "kg"), ("Air Mineral", "dus"), ("Selimut", "lembar"), ("Mie Instan", "dus"),
                 ("Tenda", "unit"), ("Obat-obatan", "paket"), ("Pakaian Layak", "paket"), ("Minyak Goreng", "liter")]
DAFTAR_POSKO = [
    ("K01", "Posko Induk", "Kecamatan Tengah"), ("K02", "Posko Utara", "Desa Sukamaju"),
    ("K03", "Posko Timur", "Desa Harapan"), ("K04", "Posko Selatan", "Desa Makmur"),
    ("K05", "Posko Barat", "Desa Lestari"), ("K06", "Posko Pengungsian", "Lapangan Kota"),
    ("K07", "Posko Kesehatan", "Puskesmas Simulasi"), ("K08", "Posko Logistik", "Gudang Simulasi"),
    ("K09", "Posko Dapur Umum", "Balai Desa Simulasi"), ("K10", "Posko Pesisir", "Desa Teluk Damai"),
]
JALUR_POSKO = [
    ("K01", "K02", 5), ("K01", "K03", 8), ("K01", "K08", 3), ("K02", "K04", 4),
    ("K03", "K04", 6), ("K03", "K05", 3), ("K04", "K06", 7), ("K05", "K06", 2),
    ("K06", "K07", 9), ("K08", "K09", 4), ("K09", "K05", 5), ("K06", "K10", 6),
    ("K07", "K10", 8),
]
STATUS_DISTRIBUSI = ["Selesai", "Diproses", "Dibatalkan"]


def _nomor_acak(jumlah, acak):
    nomor = list(range(1, jumlah + 1))
    acak.shuffle(nomor)
    return nomor


def buat_penerima(jumlah, benih=2026):
    acak = random.Random(benih)
    hasil = ArrayDinamis()
    for nomor in _nomor_acak(jumlah, acak):
        nama = acak.choice(NAMA_DEPAN) + " " + acak.choice(NAMA_BELAKANG)
        hasil.tambah(Penerima(f"P{nomor:05d}", nama, acak.randint(1, 8), acak.choice(LOKASI)))
    return hasil


def buat_bantuan(jumlah, benih=2027):
    acak = random.Random(benih)
    hasil = ArrayDinamis()
    for nomor in _nomor_acak(jumlah, acak):
        jenis, satuan = acak.choice(JENIS_BANTUAN)
        hasil.tambah(Bantuan(f"B{nomor:05d}", jenis, acak.randint(50, 5000), satuan))
    return hasil


def buat_posko():
    hasil = ArrayDinamis()
    for id_posko, nama, lokasi in DAFTAR_POSKO:
        hasil.tambah(Posko(id_posko, nama, lokasi))
    return hasil


def buat_relawan(jumlah=50, benih=2028):
    acak = random.Random(benih)
    hasil = ArrayDinamis()
    for nomor in range(1, jumlah + 1):
        nama = acak.choice(NAMA_DEPAN) + " " + acak.choice(NAMA_BELAKANG)
        hasil.tambah(Relawan(f"R{nomor:03d}", nama, acak.choice(DAFTAR_POSKO)[0]))
    return hasil


def buat_distribusi(jumlah=100, jumlah_penerima=100, jumlah_bantuan=100, benih=2029):
    acak = random.Random(benih)
    hasil = ArrayDinamis()
    for nomor in range(1, jumlah + 1):
        id_penerima = f"P{acak.randint(1, jumlah_penerima):05d}"
        id_bantuan = f"B{acak.randint(1, jumlah_bantuan):05d}"
        tanggal = f"2026-11-{acak.randint(1, 12):02d}"
        hasil.tambah(Distribusi(f"D{nomor:05d}", id_penerima, id_bantuan, tanggal,
                                acak.choice(STATUS_DISTRIBUSI)))
    return hasil


def _simpan_csv(nama_file, judul_kolom, daftar_baris):
    os.makedirs(FOLDER_DATA, exist_ok=True)
    jalur = os.path.join(FOLDER_DATA, nama_file)
    with open(jalur, "w", newline="", encoding="utf-8") as berkas:
        penulis = csv.writer(berkas)
        penulis.writerow(judul_kolom)
        for baris in daftar_baris:
            penulis.writerow(baris)
    print(f"Tersimpan: data_uji/{nama_file}")


def simpan_semua():
    for ukuran in [100, 1000, 10000]:
        _simpan_csv(f"penerima_{ukuran}.csv",
                    ["id_penerima", "nama", "jumlah_keluarga", "lokasi"],
                    [[p.id_penerima, p.nama, p.jumlah_keluarga, p.lokasi]
                     for p in buat_penerima(ukuran)])
        _simpan_csv(f"bantuan_{ukuran}.csv",
                    ["id_bantuan", "jenis", "jumlah", "satuan"],
                    [[b.id_bantuan, b.jenis, b.jumlah, b.satuan]
                     for b in buat_bantuan(ukuran)])
    _simpan_csv("posko.csv", ["id_posko", "nama", "lokasi"],
                [[p.id_posko, p.nama, p.lokasi] for p in buat_posko()])
    _simpan_csv("jalur_posko.csv", ["id_asal", "id_tujuan", "jarak_km"], JALUR_POSKO)
    _simpan_csv("relawan.csv", ["id_relawan", "nama", "id_posko"],
                [[r.id_relawan, r.nama, r.id_posko] for r in buat_relawan()])
    _simpan_csv("distribusi.csv",
                ["id_distribusi", "id_penerima", "id_bantuan", "tanggal", "status"],
                [[d.id_distribusi, d.id_penerima, d.id_bantuan, d.tanggal, d.status]
                 for d in buat_distribusi()])


if __name__ == "__main__":
    simpan_semua()
