from entitas.posko import Posko
from struktur_data.graph_posko import GraphPosko


def garis(judul):
    print("\n" + "=" * 50)
    print(judul)
    print("=" * 50)


def gabung(daftar):
    teks = ""
    for item in daftar:
        teks += item + " -> "
    return teks[:-4]


def buat_graph_utama():
    graph = GraphPosko(berarah=False, berbobot=True)
    nama_posko = [
        ("K01", "Posko Induk", "Kecamatan Tengah"),
        ("K02", "Posko Utara", "Desa Sukamaju"),
        ("K03", "Posko Timur", "Desa Harapan"),
        ("K04", "Posko Selatan", "Desa Makmur"),
        ("K05", "Posko Barat", "Desa Lestari"),
        ("K06", "Posko Pengungsian", "Lapangan Kota"),
        ("K07", "Posko Kesehatan", "Puskesmas Simulasi"),
    ]
    for id_posko, nama, lokasi in nama_posko:
        graph.tambah_simpul(Posko(id_posko, nama, lokasi))
    jalur = [
        ("K01", "K02", 5), ("K01", "K03", 8), ("K02", "K04", 4),
        ("K03", "K04", 6), ("K03", "K05", 3), ("K04", "K06", 7),
        ("K05", "K06", 2), ("K06", "K07", 9),
    ]
    for asal, tujuan, jarak in jalur:
        graph.tambah_sisi(asal, tujuan, jarak)
    return graph


def demo_graph_utama():
    garis("1. GRAPH UTAMA - hubungan antarposko")
    graph = buat_graph_utama()
    print("Simpul (vertex) = posko:")
    for simpul in graph.daftar_simpul:
        print(f"  {simpul.data}")
    print(f"\nJumlah simpul: {len(graph)}, jumlah sisi (edge): {graph.jumlah_sisi}")
    print(f"Jenis graph  : {graph.jenis_graph()}")
    print("Alasan: jalan antarposko bisa dilalui dua arah, bobot = jarak (km)")
    print("\nAdjacency list (tetangga dan bobot jarak km):")
    graph.tampilkan()
    return graph


def demo_bfs_dfs(graph):
    garis("2. BFS dan DFS")
    for awal in ["K01", "K06"]:
        print(f"Simpul awal {awal}:")
        print(f"  BFS: {gabung(graph.bfs(awal))}")
        print(f"  DFS: {gabung(graph.dfs(awal))}")
    print("\nBFS: melebar, dikunjungi per tingkat (pakai Antrean)")
    print("DFS: mendalam dulu, baru kembali (pakai rekursi)")
    print(f"Simpul awal tidak ada (K99): {graph.bfs('K99')}")


def demo_variasi_graph():
    garis("3. VARIASI GRAPH (contoh 4 posko, 3 jalur: K01-K02, K01-K03, K02-K04)")
    pilihan = [
        (False, False, "Tidak berarah, tidak berbobot"),
        (False, True, "Tidak berarah, berbobot"),
        (True, False, "Berarah, tidak berbobot"),
        (True, True, "Berarah, berbobot"),
    ]
    for berarah, berbobot, judul in pilihan:
        graph = GraphPosko(berarah=berarah, berbobot=berbobot)
        for nomor in range(1, 5):
            graph.tambah_simpul(Posko(f"K0{nomor}", f"Posko {nomor}", "Simulasi"))
        graph.tambah_sisi("K01", "K02", 5)
        graph.tambah_sisi("K01", "K03", 8)
        graph.tambah_sisi("K02", "K04", 4)
        print(f"\n{judul}")
        graph.tampilkan()
        print(f"  BFS dari K04: {gabung(graph.bfs('K04'))}")
    print("\nPerbedaan:")
    print("- Tidak berarah: tiap sisi disimpan 2 kali (A ke B dan B ke A)")
    print("- Berarah: tiap sisi disimpan 1 kali, hanya dari asal ke tujuan")
    print("- Berbobot: tiap sisi membawa nilai (misal jarak km)")
    print("- Tidak berbobot: semua sisi dianggap sama (bobot 1)")


if __name__ == "__main__":
    graph_utama = demo_graph_utama()
    demo_bfs_dfs(graph_utama)
    demo_variasi_graph()
