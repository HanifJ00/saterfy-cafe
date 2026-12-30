from django.db import models

class MenuItem(models.Model):
    nama = models.CharField(max_length=100)
    harga = models.PositiveIntegerField()
    gambar = models.ImageField(upload_to='menu/', blank=True)

    def __str__(self):
        return self.nama

class Pesanan(models.Model):
    nama = models.CharField(max_length=100)
    meja = models.PositiveIntegerField()
    total = models.PositiveIntegerField()
    dibuat = models.DateTimeField(auto_now_add=True)
    lunas = models.BooleanField(default=False)

    def __str__(self):
        return f"Pesanan {self.nama} - Meja {self.meja}"

class DetailPesanan(models.Model):
    pesanan = models.ForeignKey(Pesanan, on_delete=models.CASCADE)
    menu = models.ForeignKey(MenuItem, on_delete=models.PROTECT)
    jumlah = models.PositiveIntegerField()