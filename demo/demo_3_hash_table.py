from entitas.bantuan import Bantuan
from struktur_data.hash_table import HashTable


def garis(judul):
    print("\n" + "=" * 50)
    print(judul)
    print("=" * 50)


def buat_bantuan(nomor):
    jenis = ["Beras", "Air Mineral", "Selimut", "Mie Instan", "Tenda"]
    satuan = ["kg", "dus", "lembar", "dus", "unit"]
    urutan = nomor % 5
    return Bantuan(f"B{nomor:03d}", jenis[urutan], 100 + nomor, satuan[urutan])


def demo_fungsi_hash():
    garis("1. FUNGSI HASH")
    tabel = HashTable(kapasitas=10)
    print("Rumus: nilai = nilai * 31 + kode_karakter, lalu nilai % kapasitas")
    print(f"Kapasitas (m) = {tabel.kapasitas}\n")
    for kunci in ["B001", "B002", "B003", "B010"]:
        print(f"{kunci} -> indeks {tabel.fungsi_hash(kunci)}")


def demo_collision():
    garis("2. COLLISION dan CHAINING")
    tabel = HashTable(kapasitas=10)
    for nomor in [1, 2, 3, 10, 11]:
        tabel.insert(buat_bantuan(nomor))
    tabel.tampilkan()
    print(f"\nB001 dan B010 sama-sama indeks {tabel.fungsi_hash('B001')} -> TABRAKAN")
    print("Penanganan: chaining, data disambung dalam linked list di ember yang sama")
    print(f"Jumlah tabrakan tercatat: {tabel.jumlah_tabrakan}")


def demo_search_delete():
    garis("3. SEARCH dan DELETE")
    tabel = HashTable(kapasitas=10)
    for nomor in [1, 2, 3, 10, 11]:
        tabel.insert(buat_bantuan(nomor))
    print(f"Cari B010 -> {tabel.search('B010')}")
    print(f"Cari B999 -> {tabel.search('B999')}")
    print(f"Hapus B001 -> {tabel.delete('B001')}")
    print(f"Hapus B999 -> {tabel.delete('B999')}")
    print(f"Insert B002 lagi -> {tabel.insert(buat_bantuan(2))} (ID kembar ditolak)\n")
    tabel.tampilkan()


def demo_load_factor_resize():
    garis("4. LOAD FACTOR dan RESIZING")
    tabel = HashTable(kapasitas=5)
    print(f"Batas load factor = {tabel.BATAS_FAKTOR_BEBAN}, kapasitas awal = {tabel.kapasitas}\n")
    print(f"{'Insert':8}{'n':>3}{'m':>4}{'LF (n/m)':>10}  Keterangan")
    for nomor in range(1, 9):
        kapasitas_lama = tabel.kapasitas
        tabel.insert(buat_bantuan(nomor))
        keterangan = ""
        if tabel.kapasitas != kapasitas_lama:
            lf_sebelum = tabel.jumlah / kapasitas_lama
            keterangan = (f"sebelum resize LF = {tabel.jumlah}/{kapasitas_lama} = {lf_sebelum:.2f} "
                          f"(> {tabel.BATAS_FAKTOR_BEBAN}) -> kapasitas {kapasitas_lama} jadi {tabel.kapasitas}")
        print(f"B{nomor:03d}{'':4}{tabel.jumlah:>3}{tabel.kapasitas:>4}{tabel.faktor_beban():>10.2f}  {keterangan}")
    print(f"\nTotal resize: {tabel.jumlah_resize}")
    print("Isi tabel akhir (semua data di-hash ulang ke kapasitas baru):")
    tabel.tampilkan()


if __name__ == "__main__":
    demo_fungsi_hash()
    demo_collision()
    demo_search_delete()
    demo_load_factor_resize()
