class Penguji:
    def __init__(self, nama):
        self.nama = nama
        self.lulus = 0
        self.gagal = 0

    def kelompok(self, judul):
        print(f"\n[{judul}]")

    def cek(self, kondisi, deskripsi):
        if kondisi:
            self.lulus += 1
            print(f"  LULUS  {deskripsi}")
        else:
            self.gagal += 1
            print(f"  GAGAL  {deskripsi}")

    def cek_error(self, fungsi, jenis_error, deskripsi):
        try:
            fungsi()
        except jenis_error:
            self.cek(True, deskripsi)
        else:
            self.cek(False, deskripsi)

    def ringkasan(self):
        total = self.lulus + self.gagal
        print(f"\n{self.nama}: {self.lulus}/{total} pengujian lulus")
        return self.gagal == 0


def ke_teks(daftar, nama_atribut=None):
    hasil = []
    for item in daftar:
        hasil.append(getattr(item, nama_atribut) if nama_atribut else item)
    return hasil
