class Motor:
    def __init__(self, nama, plat, kerusakan, tingkat):
        self.nama = nama
        self.plat = plat
        self.kerusakan = kerusakan
        self.tingkat = tingkat

    def __str__(self):
        return f"{self.plat} - {self.nama} ({self.kerusakan})"