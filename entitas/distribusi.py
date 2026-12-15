class Distribusi:
    def __init__(self, id_distribusi, id_penerima, id_bantuan, tanggal, status="Diproses"):
        self.id_distribusi = id_distribusi
        self.id_penerima = id_penerima
        self.id_bantuan = id_bantuan
        self.tanggal = tanggal
        self.status = status

    def __str__(self):
        return (f"{self.id_distribusi} | Penerima {self.id_penerima} | "
                f"Bantuan {self.id_bantuan} | {self.tanggal} | {self.status}")
