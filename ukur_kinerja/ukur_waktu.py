import csv
import os

from alat.muat_data import muat_penerima, muat_bantuan
from alat.pengukur_waktu import ukur, ukur_bangun
from struktur_data.antrean import Antrean
from struktur_data.array_dinamis import ArrayDinamis
from struktur_data.bst import BST
from struktur_data.hash_table import HashTable
from struktur_data.linked_list import LinkedList
from struktur_data.stack import Stack

UKURAN = [100, 1000, 10000]
JUMLAH_SAMPEL = 100
BATAS_BST_MIRING = 1000
FOLDER_HASIL = os.path.join(os.path.dirname(__file__), "hasil")

TEORI = {
    ("Array Dinamis", "insert"): "O(1) amortisasi",
    ("Array Dinamis", "search"): "O(n)",
    ("Array Dinamis", "delete"): "O(n)",
    ("Linked List", "insert"): "O(1) (ada ekor)",
    ("Linked List", "search"): "O(n)",
    ("Linked List", "delete"): "O(n)",
    ("BST seimbang", "insert"): "O(log n)",
    ("BST seimbang", "search"): "O(log n)",
    ("BST seimbang", "delete"): "O(log n)",
    ("BST miring", "insert"): "O(n)",
    ("BST miring", "search"): "O(n)",
    ("BST miring", "delete"): "O(n)",
    ("Hash Table", "insert"): "O(1) rata-rata",
    ("Hash Table", "search"): "O(1) rata-rata",
    ("Hash Table", "delete"): "O(1) rata-rata",
    ("Stack", "insert"): "O(1) (push)",
    ("Stack", "delete"): "O(1) (pop)",
    ("Antrean", "insert"): "O(1) (enqueue)",
    ("Antrean", "delete"): "O(1) (dequeue)",
}


def ambil_sampel(daftar, nama_atribut):
    langkah = max(1, len(daftar) // JUMLAH_SAMPEL)
    sampel = []
    for indeks in range(0, len(daftar), langkah):
        sampel.append(getattr(daftar.ambil(indeks), nama_atribut))
    return sampel[:JUMLAH_SAMPEL]


def terbalik(sampel):
    return sampel[::-1]


def mikro_per_operasi(sampel, operasi):
    def jalankan():
        for kunci in sampel:
            operasi(kunci)
    return ukur(jalankan) / len(sampel) * 1e6


def mikro_bangun(detik, jumlah):
    return detik / jumlah * 1e6


def ukur_array(data, sampel):
    def bangun():
        susunan = ArrayDinamis()
        for item in data:
            susunan.tambah(item)
        return susunan

    susunan, detik = ukur_bangun(bangun)

    def hapus(kunci):
        susunan.hapus(susunan.cari("id_penerima", kunci))

    return {
        "insert": mikro_bangun(detik, len(data)),
        "search": mikro_per_operasi(sampel, lambda k: susunan.cari("id_penerima", k)),
        "delete": mikro_per_operasi(terbalik(sampel), hapus),
    }


def ukur_linked_list(data, sampel):
    def bangun():
        daftar = LinkedList()
        for item in data:
            daftar.tambah_belakang(item)
        return daftar

    daftar, detik = ukur_bangun(bangun)
    return {
        "insert": mikro_bangun(detik, len(data)),
        "search": mikro_per_operasi(sampel, lambda k: daftar.cari("id_penerima", k)),
        "delete": mikro_per_operasi(terbalik(sampel), lambda k: daftar.hapus("id_penerima", k)),
    }


def buat_pohon(data):
    pohon = BST("id_penerima")
    for item in data:
        pohon.insert(item)
    return pohon


def ukur_bst(data, sampel):
    pohon, detik = ukur_bangun(lambda: buat_pohon(data))
    return {
        "insert": mikro_bangun(detik, len(data)),
        "search": mikro_per_operasi(sampel, pohon.search),
        "delete": mikro_per_operasi(terbalik(sampel), pohon.delete),
    }


def ukur_hash(data, sampel):
    def bangun():
        tabel = HashTable(kapasitas=5, nama_kunci="id_bantuan")
        for item in data:
            tabel.insert(item)
        return tabel

    tabel, detik = ukur_bangun(bangun)
    info = (tabel.kapasitas, tabel.jumlah_resize, tabel.jumlah_tabrakan, tabel.faktor_beban())
    return {
        "insert": mikro_bangun(detik, len(data)),
        "search": mikro_per_operasi(sampel, tabel.search),
        "delete": mikro_per_operasi(terbalik(sampel), tabel.delete),
    }, info


def ukur_stack(data):
    def bangun():
        tumpukan = Stack()
        for item in data:
            tumpukan.push(item)
        return tumpukan

    tumpukan, detik = ukur_bangun(bangun)
    jumlah = len(data)

    def kosongkan():
        for _ in range(jumlah):
            tumpukan.pop()

    return {"insert": mikro_bangun(detik, jumlah),
            "delete": mikro_bangun(ukur(kosongkan), jumlah)}


def ukur_antrean(data):
    def bangun():
        antrean = Antrean()
        for item in data:
            antrean.enqueue(item)
        return antrean

    antrean, detik = ukur_bangun(bangun)
    jumlah = len(data)

    def kosongkan():
        for _ in range(jumlah):
            antrean.dequeue()

    return {"insert": mikro_bangun(detik, jumlah),
            "delete": mikro_bangun(ukur(kosongkan), jumlah)}


def ukur_satu_ukuran(ukuran):
    penerima = muat_penerima(f"penerima_{ukuran}.csv")
    bantuan = muat_bantuan(f"bantuan_{ukuran}.csv")
    sampel_penerima = ambil_sampel(penerima, "id_penerima")
    sampel_bantuan = ambil_sampel(bantuan, "id_bantuan")

    hasil = {}
    hasil["Array Dinamis"] = ukur_array(penerima, sampel_penerima)
    hasil["Linked List"] = ukur_linked_list(penerima, sampel_penerima)
    hasil["BST seimbang"] = ukur_bst(penerima, sampel_penerima)
    if ukuran <= BATAS_BST_MIRING:
        urut = buat_pohon(penerima).inorder()
        hasil["BST miring"] = ukur_bst(urut, sampel_penerima)
    hasil["Hash Table"], info_hash = ukur_hash(bantuan, sampel_bantuan)
    hasil["Stack"] = ukur_stack(penerima)
    hasil["Antrean"] = ukur_antrean(penerima)
    return hasil, info_hash


def kumpulkan(daftar_ukuran):
    tabel = {}
    info_hash = {}
    for ukuran in daftar_ukuran:
        print(f"Mengukur {ukuran} record ...")
        hasil, info = ukur_satu_ukuran(ukuran)
        info_hash[ukuran] = info
        for struktur, operasi in hasil.items():
            for nama_operasi, mikro in operasi.items():
                tabel.setdefault((struktur, nama_operasi), {})[ukuran] = mikro
    return tabel, info_hash


def cetak_tabel(tabel, daftar_ukuran):
    print("\nWaktu rata-rata per operasi (mikrodetik)")
    judul = f"{'Struktur':<14}{'Operasi':<8}"
    for ukuran in daftar_ukuran:
        judul += f"{ukuran:>12,}".replace(",", ".")
    judul += f"{'Rasio':>9}  Teori"
    print(judul)
    print("-" * len(judul))
    for (struktur, operasi), nilai in tabel.items():
        baris = f"{struktur:<14}{operasi:<8}"
        for ukuran in daftar_ukuran:
            baris += f"{nilai[ukuran]:>12.2f}" if ukuran in nilai else f"{'-':>12}"
        ukuran_ada = [u for u in daftar_ukuran if u in nilai]
        rasio = nilai[ukuran_ada[-1]] / nilai[ukuran_ada[0]] if len(ukuran_ada) > 1 else 0
        baris += f"{rasio:>8.1f}x  {TEORI[(struktur, operasi)]}"
        print(baris)
    print("\nRasio = waktu ukuran terbesar / terkecil. Jika data naik 100x:")
    print("O(1) kira-kira 1x, O(log n) kira-kira 2x, O(n) kira-kira 100x.")
    print("BST miring hanya sampai 1.000 data (data naik 10x, O(n) kira-kira 10x).")


def cetak_info_hash(info_hash):
    print("\nKondisi akhir Hash Table (insert dari kapasitas awal 5):")
    for ukuran, (kapasitas, resize, tabrakan, beban) in info_hash.items():
        print(f"  {ukuran:>6} data -> kapasitas {kapasitas}, resize {resize}x, "
              f"tabrakan {tabrakan}, load factor {beban:.2f}")


def simpan_csv(tabel):
    os.makedirs(FOLDER_HASIL, exist_ok=True)
    jalur = os.path.join(FOLDER_HASIL, "hasil_kinerja.csv")
    with open(jalur, "w", newline="", encoding="utf-8") as berkas:
        penulis = csv.writer(berkas)
        penulis.writerow(["struktur", "operasi", "ukuran", "mikrodetik"])
        for (struktur, operasi), nilai in tabel.items():
            for ukuran, mikro in nilai.items():
                penulis.writerow([struktur, operasi, ukuran, f"{mikro:.4f}"])
    return jalur


def simpan_grafik(tabel):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return None
    gambar, sumbu = plt.subplots(1, 3, figsize=(15, 4.5))
    for indeks, operasi in enumerate(["insert", "search", "delete"]):
        for (struktur, nama_operasi), nilai in tabel.items():
            if nama_operasi == operasi:
                sumbu[indeks].plot(list(nilai.keys()), list(nilai.values()),
                                   marker="o", label=struktur)
        sumbu[indeks].set_xscale("log")
        sumbu[indeks].set_yscale("log")
        sumbu[indeks].set_title(f"Operasi {operasi}")
        sumbu[indeks].set_xlabel("Jumlah data (n)")
        sumbu[indeks].set_ylabel("Mikrodetik per operasi")
        sumbu[indeks].grid(True, which="both", alpha=0.3)
        sumbu[indeks].legend(fontsize=8)
    gambar.tight_layout()
    os.makedirs(FOLDER_HASIL, exist_ok=True)
    jalur = os.path.join(FOLDER_HASIL, "grafik_kinerja.png")
    gambar.savefig(jalur, dpi=120)
    plt.close(gambar)
    return jalur


def jalankan_pengukuran(daftar_ukuran=None):
    if daftar_ukuran is None:
        daftar_ukuran = UKURAN
    tabel, info_hash = kumpulkan(daftar_ukuran)
    cetak_tabel(tabel, daftar_ukuran)
    cetak_info_hash(info_hash)
    print(f"\nHasil CSV    : {simpan_csv(tabel)}")
    jalur_grafik = simpan_grafik(tabel)
    print(f"Grafik       : {jalur_grafik if jalur_grafik else 'dilewati (matplotlib belum terpasang)'}")


if __name__ == "__main__":
    jalankan_pengukuran()
