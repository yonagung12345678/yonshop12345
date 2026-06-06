from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('register/', views.register, name='register'),

    path('dashboard-user/', views.dashboard_user, name='dashboard_user'),

    path('dashboard-admin/', views.dashboard_admin, name='dashboard_admin'),

    path('redirect/', views.redirect_dashboard, name='redirect_dashboard'),

    path('produk/', views.produk_list, name='produk_list'),

    path('produk/tambah/', views.produk_tambah, name='produk_tambah'),

    path('produk/edit/<int:id>/', views.produk_edit, name='produk_edit'),

    path('produk/hapus/<int:id>/', views.produk_hapus, name='produk_hapus'),

    path(
    'keranjang/',
    views.keranjang,
    name='keranjang'
),

path(
    'keranjang/tambah/<int:id>/',
    views.tambah_keranjang,
    name='tambah_keranjang'
),

path(
    'checkout/',
    views.checkout,
    name='checkout'
),

path(
    'riwayat/',
    views.riwayat,
    name='riwayat'
),

path(
    'laporan/',
    views.laporan,
    name='laporan'
),

path(
    'users/',
    views.daftar_user,
    name='daftar_user'
),

path(
    'kelola-pesanan/',
    views.kelola_pesanan,
    name='kelola_pesanan'
),

path(
    'hapus-pesanan/<int:id>/',
    views.hapus_pesanan,
    name='hapus_pesanan'
),

path(
    'logout/',
    views.logout_user,
    name='logout'
),

path(
    'upload-transfer/<int:id>/',
    views.upload_transfer,
    name='upload_transfer'
),

path(
    'laporan-pdf/',
    views.laporan_pdf,
    name='laporan_pdf'
),
path(
    'laporan-excel/',
    views.laporan_excel,
    name='laporan_excel'
),

path(
    'keranjang/hapus/<int:id>/',
    views.hapus_item_keranjang,
    name='hapus_item_keranjang'
),

path(
    'detail-pesanan/<int:id>/',
    views.detail_pesanan,
    name='detail_pesanan'
),

path(
    'pembayaran-berhasil/',
    views.pembayaran_berhasil,
    name='pembayaran_berhasil'
),

path(
    'batalkan-pesanan/<int:id>/',
    views.batalkan_pesanan,
    name='batalkan_pesanan'
),
path(
    'riwayat/',
    views.riwayat,
    name='riwayat'
),

path(
    'hapus-semua-riwayat/',
    views.hapus_semua_riwayat,
    name='hapus_semua_riwayat'
),
path(
    'riwayat/',
    views.riwayat,
    name='riwayat'
),
]


