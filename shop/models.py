from django.db import models
from django.contrib.auth.models import User

class Kategori(models.Model):
    nama = models.CharField(max_length=100)

    def __str__(self):
        return self.nama


class Produk(models.Model):
    nama = models.CharField(max_length=200)
    kategori = models.ForeignKey(Kategori,on_delete=models.CASCADE)
    harga = models.IntegerField()
    stok = models.IntegerField()
    gambar = models.ImageField(upload_to='produk/')
    deskripsi = models.TextField()

    rating = models.FloatField(default=0)
    diskon = models.IntegerField(default=0)

class Pesanan(models.Model):

    STATUS_CHOICES = [
        ('Diproses', 'Diproses'),
        ('Dikirim', 'Dikirim'),
        ('Selesai', 'Selesai'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    tanggal = models.DateTimeField(
        auto_now_add=True
    )

    total = models.IntegerField(
        default=0
    )

    status = models.CharField(
    max_length=20,
    default='Keranjang'
)

    status = models.CharField(
    max_length=20,
    choices=[
        ('Keranjang', 'Keranjang'),
        ('Diproses', 'Diproses'),
        ('Dikirim', 'Dikirim'),
        ('Selesai', 'Selesai'),
    ],
    default='Keranjang'
)
    
    metode_pembayaran = models.CharField(
    max_length=50,
    default='Transfer Bank'
)

    bukti_transfer = models.ImageField(
        upload_to='transfer/',
        blank=True,
        null=True
    )

    def __str__(self):
        return f"Pesanan {self.id}"
    
class DetailPesanan(models.Model):

    pesanan = models.ForeignKey(
        Pesanan,
        on_delete=models.CASCADE
    )

    produk = models.ForeignKey(
        Produk,
        on_delete=models.CASCADE
    )

    jumlah = models.IntegerField(
        default=1
    )

    subtotal = models.IntegerField(
        default=0
    )

    def __str__(self):
        return f"Detail Pesanan {self.id}"