class Posko:
    def __init__(self, id_posko, nama, lokasi):
        self.id_posko = id_posko
        self.nama = nama
        self.lokasi = lokasi

    def __str__(self):
        return f"{self.id_posko} | {self.nama} | {self.lokasi}"
