from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import logout
from django.http import FileResponse
from reportlab.pdfgen import canvas
import io

from .models import Produk
from .forms import RegisterForm
from .forms_produk import ProdukForm
from .models import Produk
from .models import Pesanan
from .models import DetailPesanan
from openpyxl import Workbook


def home(request):

    keyword = request.GET.get('q')

    if keyword:
        produk = Produk.objects.filter(
            nama__icontains=keyword
        )
    else:
        produk = Produk.objects.all()

    return render(
        request,
        'home.html',
        {
            'produk': produk
        }
    )


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = RegisterForm()

    return render(
        request,
        'register.html',
        {'form': form}
    )


@login_required
def dashboard_user(request):
    return render(
        request,
        'dashboard_user.html'
    )


@login_required
def dashboard_admin(request):

    if not request.user.is_superuser:
        return HttpResponse("Akses ditolak!")

    total_produk = Produk.objects.count()

    total_user = User.objects.count()

    total_pesanan = Pesanan.objects.count()

    total_penjualan = sum(
        p.total
        for p in Pesanan.objects.all()
    )

    return render(
        request,
        'dashboard_admin.html',
        {
            'total_produk': total_produk,
            'total_user': total_user,
            'total_pesanan': total_pesanan,
            'total_penjualan': total_penjualan,
        }
    )

@login_required
def produk_list(request):

    produk = Produk.objects.all()

    return render(
        request,
        'produk_list.html',
        {
            'produk': produk
        }
    )

@login_required
def produk_tambah(request):

    if request.method == 'POST':

        form = ProdukForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()

            return redirect('produk_list')

    else:
        form = ProdukForm()

    return render(
        request,
        'produk_form.html',
        {
            'form': form
        }
    )

@login_required
def produk_hapus(request, id):

    produk = Produk.objects.get(id=id)

    produk.delete()

    return redirect('produk_list')

@login_required
def produk_edit(request, id):

    produk = Produk.objects.get(id=id)

    if request.method == 'POST':

        form = ProdukForm(
            request.POST,
            request.FILES,
            instance=produk
        )

        if form.is_valid():
            form.save()

            return redirect('produk_list')

    else:
        form = ProdukForm(
            instance=produk
        )

    return render(
        request,
        'produk_form.html',
        {
            'form': form
        }
    )

@login_required
def tambah_keranjang(request, id):

    produk = Produk.objects.get(id=id)

    if produk.stok <= 0:

        return HttpResponse(
        "Maaf stok habis"
    )
    

    produk = Produk.objects.get(id=id)

    pesanan = Pesanan.objects.filter(
        user=request.user,
        status='Keranjang'
    ).first()

    if pesanan is None:

        pesanan = Pesanan.objects.create(
            user=request.user,
            total=0,
            status='Keranjang'
        )

    DetailPesanan.objects.create(
        pesanan=pesanan,
        produk=produk,
        jumlah=1,
        subtotal=produk.harga
    )

    pesanan.total += produk.harga
    pesanan.save()

    return redirect('keranjang')

@login_required
def keranjang(request):

    pesanan = Pesanan.objects.filter(
        user=request.user
    ).last()

    detail = []

    if pesanan:
        detail = DetailPesanan.objects.filter(
            pesanan=pesanan
        )

    return render(
        request,
        'keranjang.html',
        {
          
            'pesanan': pesanan,
            'detail': detail
        }

    )

@login_required
def checkout(request):

    pesanan = Pesanan.objects.filter(
        user=request.user,
        status='Keranjang'
    ).first()

    if pesanan is None:
        return HttpResponse(
            "Keranjang kosong. Silakan tambahkan produk terlebih dahulu."
        )

    if request.method == 'POST':

        metode = request.POST.get(
            'metode_pembayaran'
        )

        pesanan.metode_pembayaran = metode

        if 'bukti_transfer' in request.FILES:
            pesanan.bukti_transfer = request.FILES[
                'bukti_transfer'
            ]

        detail_pesanan = DetailPesanan.objects.filter(
            pesanan=pesanan
        )

        print("PESANAN ID:", pesanan.id)
        print("JUMLAH DETAIL:", detail_pesanan.count())

        for d in detail_pesanan:

            print(
                "PRODUK:",
                d.produk.nama,
                "JUMLAH:",
                d.jumlah
            )

            produk = d.produk

            if produk.stok < d.jumlah:

                return HttpResponse(
                    f"Stok {produk.nama} tidak mencukupi"
                )

            produk.stok -= d.jumlah
            produk.save()

        pesanan.status = 'Diproses'
        pesanan.save()

        return redirect('pembayaran_berhasil')

    return render(
        request,
        'checkout.html',
        {
            'pesanan': pesanan
        }
    )

@login_required
def riwayat(request):

    pesanan = Pesanan.objects.filter(
        user=request.user
    )

    return render(
        request,
        'riwayat.html',
        {
            'pesanan': pesanan
        }
    )

@login_required
def laporan(request):

    if not request.user.is_superuser:
        return HttpResponse(
            "Akses Ditolak"
        )

    pesanan = Pesanan.objects.all()

    total_penjualan = sum(
        p.total for p in pesanan
    )

    return render(
        request,
        'laporan.html',
        {
            'pesanan': pesanan,
            'total_penjualan': total_penjualan
        }
    )

@login_required
def daftar_user(request):

    if not request.user.is_superuser:
        return HttpResponse("Akses Ditolak")

    users = User.objects.all()

    return render(
        request,
        'daftar_user.html',
        {
            'users': users
        }
    )

@login_required
def kelola_pesanan(request):

    if not request.user.is_superuser:
        return HttpResponse("Akses Ditolak")

    pesanan = Pesanan.objects.all()

    return render(
        request,
        'kelola_pesanan.html',
        {
            'pesanan': pesanan
        }
    )

@login_required
def hapus_pesanan(request, id):

    if not request.user.is_superuser:
        return HttpResponse(
            "Akses Ditolak"
        )

    pesanan = Pesanan.objects.get(
        id=id
    )

    pesanan.delete()

    return redirect(
        'kelola_pesanan'
    )

def logout_user(request):

    logout(request)

    return redirect('login')

@login_required
def upload_transfer(request, id):

    pesanan = Pesanan.objects.get(id=id)

    if request.method == 'POST':

        if 'bukti' in request.FILES:
            pesanan.bukti_transfer = request.FILES['bukti']
            pesanan.save()

        return redirect('riwayat')

    return render(
        request,
        'upload_transfer.html',
        {
            'pesanan': pesanan
        }
    )

@login_required
def laporan_pdf(request):

    if not request.user.is_superuser:
        return HttpResponse("Akses Ditolak")

    buffer = io.BytesIO()

    p = canvas.Canvas(buffer)

    p.setTitle("Laporan Penjualan YonShop")

    p.drawString(
        100,
        800,
        "LAPORAN PENJUALAN YONSHOP"
    )

    y = 760

    pesanan = Pesanan.objects.all()

    for item in pesanan:

        p.drawString(
            50,
            y,
            f"Pesanan #{item.id}"
        )

        p.drawString(
            180,
            y,
            f"User: {item.user.username}"
        )

        p.drawString(
            350,
            y,
            f"Rp {item.total}"
        )

        y -= 25

    p.save()

    buffer.seek(0)

    return FileResponse(
        buffer,
        as_attachment=True,
        filename='laporan_yonshop.pdf'
    )

@login_required
def laporan_excel(request):

    if not request.user.is_superuser:
        return HttpResponse("Akses Ditolak")

    wb = Workbook()

    ws = wb.active

    ws.title = "Penjualan"

    ws.append([
        "ID",
        "User",
        "Total",
        "Status"
    ])

    pesanan = Pesanan.objects.all()

    for p in pesanan:

        ws.append([
            p.id,
            p.user.username,
            p.total,
            p.status
        ])

    response = HttpResponse(
        content_type=
        'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

    response[
        'Content-Disposition'
    ] = 'attachment; filename=laporan_yonshop.xlsx'

    wb.save(response)

    return response

@login_required
def hapus_item_keranjang(request, id):

    detail = DetailPesanan.objects.get(
        id=id
    )

    pesanan = detail.pesanan

    pesanan.total -= detail.subtotal

    pesanan.save()

    detail.delete()

    return redirect(
        'keranjang'
    
    )

@login_required
def detail_pesanan(request, id):

    pesanan = Pesanan.objects.get(id=id)

    detail = DetailPesanan.objects.filter(
        pesanan=pesanan
    )

    return render(
        request,
        'detail_pesanan.html',
        {
            'pesanan': pesanan,
            'detail': detail
        }
    )

@login_required
def pembayaran_berhasil(request):

    return render(
        request,
        'pembayaran_berhasil.html'
    )

@login_required
def batalkan_pesanan(request, id):

    pesanan = Pesanan.objects.get(
        id=id,
        user=request.user
    )

    # hanya boleh dibatalkan jika belum dikirim
    if pesanan.status in ['Keranjang', 'Diproses']:

        detail = DetailPesanan.objects.filter(
            pesanan=pesanan
        )

        # kembalikan stok
        for d in detail:

            produk = d.produk

            produk.stok += d.jumlah

            produk.save()

        pesanan.status = 'Dibatalkan'
        pesanan.save()

    return redirect('riwayat')

@login_required
def hapus_semua_riwayat(request):

    Pesanan.objects.filter(
        user=request.user
    ).delete()

    return redirect('riwayat')

def redirect_dashboard(request):

    if request.user.is_superuser:
        return redirect('dashboard_admin')

    return redirect('dashboard_user')