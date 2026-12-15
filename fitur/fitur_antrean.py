from struktur_data.antrean import Antrean


class FiturAntrean:
    def __init__(self, fitur_penerima):
        self.fitur_penerima = fitur_penerima
        self.antrean = Antrean()

    def daftar(self, id_penerima):
        penerima = self.fitur_penerima.cari(id_penerima)
        if penerima is None:
            return False, f"Penerima {id_penerima} tidak ditemukan"
        if self.antrean.berisi(penerima):
            return False, f"Penerima {id_penerima} sudah ada dalam antrean"
        self.antrean.enqueue(penerima)
        return True, f"Penerima {id_penerima} masuk antrean nomor {len(self.antrean)}"

    def layani(self):
        while not self.antrean.kosong():
            penerima = self.antrean.dequeue()
            if self.fitur_penerima.cari(penerima.id_penerima) is penerima:
                return penerima
        return None

    def lihat_depan(self):
        return self.antrean.peek()

    def tampilkan(self):
        if self.antrean.kosong():
            print("Antrean kosong")
            return
        self.antrean.tampilkan()

    def __len__(self):
        return len(self.antrean)
