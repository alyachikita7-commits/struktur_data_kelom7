class Bantuan:
    def __init__(self, id_bantuan, jenis, jumlah, satuan):
        if jumlah < 0:
            raise ValueError("Jumlah bantuan tidak boleh negatif")
        self.id_bantuan = id_bantuan
        self.jenis = jenis
        self.jumlah = jumlah
        self.satuan = satuan

    def __str__(self):
        return f"{self.id_bantuan} | {self.jenis} | {self.jumlah} {self.satuan}"
