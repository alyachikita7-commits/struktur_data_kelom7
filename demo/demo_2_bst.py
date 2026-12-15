from entitas.penerima import Penerima
from struktur_data.bst import BST


def garis(judul):
    print("\n" + "=" * 50)
    print(judul)
    print("=" * 50)


def gabung_id(daftar):
    teks = ""
    for penerima in daftar:
        teks += penerima.id_penerima + " "
    return teks.strip()


def bangun_pohon(urutan_id):
    pohon = BST()
    for nomor, kode in enumerate(urutan_id, start=1):
        pohon.insert(Penerima(kode, f"Penerima {nomor}", 3, "Desa Sukamaju"))
    return pohon


def tampilkan_traversal(pohon):
    print(f"Preorder  : {gabung_id(pohon.preorder())}")
    print(f"Inorder   : {gabung_id(pohon.inorder())}")
    print(f"Postorder : {gabung_id(pohon.postorder())}")


def demo_pohon_seimbang():
    garis("1. BST - INSERT dan BENTUK POHON (urutan acak)")
    urutan = ["P004", "P002", "P006", "P001", "P003", "P005", "P007"]
    print("Urutan input:", " ".join(urutan))
    pohon = bangun_pohon(urutan)
    print("\nBentuk pohon (kanan di atas, kiri di bawah):")
    pohon.tampilkan_pohon()
    print(f"\nJumlah simpul: {len(pohon)}, tinggi pohon: {pohon.tinggi()}")

    garis("2. TRAVERSAL")
    tampilkan_traversal(pohon)

    garis("3. SEARCH")
    hasil = pohon.search("P005")
    print(f"Cari P005 -> {hasil} ({pohon.langkah_terakhir} langkah)")
    hasil = pohon.search("P999")
    print(f"Cari P999 -> {hasil} ({pohon.langkah_terakhir} langkah)")

    garis("4. DELETE (3 kasus)")
    pohon.delete("P001")
    print("a) Hapus P001 (daun / tanpa anak):")
    pohon.tampilkan_pohon()
    pohon.delete("P006")
    print("\nb) Hapus P006 (dua anak, diganti P007 yang terkecil di kanan):")
    pohon.tampilkan_pohon()
    pohon.delete("P002")
    print("\nc) Hapus P002 (satu anak):")
    pohon.tampilkan_pohon()
    print(f"\nHapus P999 -> {pohon.delete('P999')} (tidak ditemukan)")
    print(f"Inorder akhir: {gabung_id(pohon.inorder())}")


def demo_pohon_miring():
    garis("5. BST SKEWED (data berurutan) vs BALANCED")
    seimbang = bangun_pohon(["P004", "P002", "P006", "P001", "P003", "P005", "P007"])
    miring = bangun_pohon(["P001", "P002", "P003", "P004", "P005", "P006", "P007"])

    print("Pohon miring (input urut P001..P007):")
    miring.tampilkan_pohon()

    seimbang.search("P007")
    langkah_seimbang = seimbang.langkah_terakhir
    miring.search("P007")
    langkah_miring = miring.langkah_terakhir

    print(f"\nTinggi balanced : {seimbang.tinggi()} -> cari P007 = {langkah_seimbang} langkah")
    print(f"Tinggi skewed   : {miring.tinggi()} -> cari P007 = {langkah_miring} langkah")
    print("Skewed membuat BST berperilaku seperti linked list: pencarian O(n)")


if __name__ == "__main__":
    demo_pohon_seimbang()
    demo_pohon_miring()
