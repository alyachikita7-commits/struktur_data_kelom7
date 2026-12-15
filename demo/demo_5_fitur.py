from entitas.penerima import Penerima
from entitas.bantuan import Bantuan
from fitur.sistem_bencana import SistemBencana


def garis(judul):
    print("\n" + "=" * 50)
    print(judul)
    print("=" * 50)


def lapor(hasil):
    berhasil, pesan = hasil
    print(("[OK]    " if berhasil else "[GAGAL] ") + pesan)


def main():
    sistem = SistemBencana()
    sistem.muat_data_awal(100)
    print(f"Data awal dimuat: {len(sistem.penerima)} penerima, {len(sistem.bantuan)} bantuan, "
          f"{len(sistem.distribusi)} distribusi, {len(sistem.posko.graph)} posko, "
          f"{len(sistem.posko.daftar_relawan)} relawan")

    garis("1. PENERIMA (Array + BST)")
    lapor(sistem.penerima.tambah(Penerima("P99001", "Ahmad Simulasi", 4, "Desa Sukamaju")))
    lapor(sistem.penerima.tambah(Penerima("P99001", "Kembar", 2, "Desa Sukamaju")))
    print("Cari P99001 lewat BST:", sistem.penerima.cari("P99001"))
    lapor(sistem.penerima.ubah("P99001", "Ahmad Simulasi", 5, "Desa Harapan"))
    print("Setelah diubah       :", sistem.penerima.cari("P99001"))
    print("\n5 penerima pertama urutan ID (inorder BST):")
    sistem.penerima.tampilkan_urut(5)

    garis("2. BANTUAN (Array + Hash Table)")
    lapor(sistem.bantuan.tambah(Bantuan("B99001", "Terpal", 300, "lembar")))
    print("Cari B99001 lewat Hash Table:", sistem.bantuan.cari("B99001"))
    lapor(sistem.bantuan.ubah_jumlah("B99001", 450))
    lapor(sistem.bantuan.ubah_jumlah("B00000", 10))
    print()
    sistem.bantuan.info_tabel()

    garis("3. ANTREAN PENERIMA (Queue / FIFO)")
    for kode in ["P99001", "P00001", "P00002", "P99001", "P77777"]:
        lapor(sistem.antrean.daftar(kode))
    print("\nIsi antrean:")
    sistem.antrean.tampilkan()
    print("\nDilayani berurutan:")
    while len(sistem.antrean) > 0:
        print("->", sistem.antrean.layani())

    garis("4. DISTRIBUSI (Linked List + Stack undo)")
    lapor(sistem.distribusi.catat("P99001", "B99001", "2026-11-12"))
    lapor(sistem.distribusi.catat("P99001", "B00001", "2026-11-12"))
    lapor(sistem.distribusi.catat("P12345", "B00001"))
    id_terbaru = f"D{sistem.distribusi.nomor_berikutnya - 1:05d}"
    lapor(sistem.distribusi.selesaikan(id_terbaru))
    lapor(sistem.distribusi.batalkan(id_terbaru))
    print("\nRiwayat distribusi P99001:")
    for distribusi in sistem.distribusi.riwayat_penerima("P99001"):
        print(" ", distribusi)
    print("\nTumpukan aksi (atas = paling baru):")
    sistem.distribusi.tampilkan_aksi()
    print("\nKoreksi berurutan (LIFO):")
    for _ in range(3):
        lapor(sistem.distribusi.koreksi_terakhir())
    print(f"\nRiwayat sekarang: {len(sistem.distribusi)} distribusi")

    garis("5. POSKO (Graph + BFS/DFS)")
    sistem.posko.tampilkan_jaringan()
    print(f"\nBFS dari K01: {sistem.posko.rangkai(sistem.posko.telusuri_bfs('K01'))}")
    print(f"DFS dari K01: {sistem.posko.rangkai(sistem.posko.telusuri_dfs('K01'))}")
    print(f"K02 terhubung ke K10? {sistem.posko.terhubung('K02', 'K10')}")
    print("\nRelawan di posko K03:")
    for relawan in sistem.posko.relawan_di_posko("K03"):
        print(" ", relawan)

    garis("6. HAPUS DATA")
    lapor(sistem.penerima.hapus("P99001"))
    lapor(sistem.penerima.hapus("P99001"))
    lapor(sistem.bantuan.hapus("B99001"))
    print(f"Penerima sekarang: {len(sistem.penerima)}, bantuan: {len(sistem.bantuan)}")


if __name__ == "__main__":
    main()
