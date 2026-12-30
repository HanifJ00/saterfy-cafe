from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import MenuItem, Pesanan, DetailPesanan

# Halaman menu
def index(request):
    daftar_menu = MenuItem.objects.all()
    return render(request, 'menu/index.html', {'daftar_menu': daftar_menu})

# Tambah satu porsi ke keranjang
@require_POST
def tambah(request, item_id):
    item = get_object_or_404(MenuItem, id=item_id)
    keranjang = request.session.get('keranjang', {})
    kunci = str(item.id)
    keranjang[kunci] = keranjang.get(kunci, 0) + 1
    request.session['keranjang'] = keranjang
    return redirect('keranjang')

# Kurangi satu porsi
@require_POST
def kurangi(request, item_id):
    keranjang = request.session.get('keranjang', {})
    kunci = str(item_id)
    if kunci in keranjang:
        keranjang[kunci] -= 1
        if keranjang[kunci] <= 0:
            del keranjang[kunci]
    request.session['keranjang'] = keranjang
    return redirect('keranjang')

# Hapus satu menu dari keranjang
@require_POST
def hapus(request, item_id):
    keranjang = request.session.get('keranjang', {})
    keranjang.pop(str(item_id), None)
    request.session['keranjang'] = keranjang
    return redirect('keranjang')

# Halaman keranjang
def lihat_keranjang(request):
    keranjang = request.session.get('keranjang', {})
    daftar = []
    total = 0
    for item in MenuItem.objects.filter(id__in=keranjang.keys()):
        jumlah = keranjang[str(item.id)]
        subtotal = item.harga * jumlah
        total += subtotal
        daftar.append({'item': item, 'jumlah': jumlah, 'subtotal': subtotal})
    return render(request, 'menu/keranjang.html', {'daftar': daftar, 'total': total})

# Simpan pesanan, lalu arahkan ke halaman bayar
@require_POST
def pesan(request):
    keranjang = request.session.get('keranjang', {})
    nama = request.POST.get('nama', '').strip()
    meja = request.POST.get('meja', '')
    items = MenuItem.objects.filter(id__in=keranjang.keys())
    if not items or not nama or not meja.isdecimal():
        return redirect('keranjang')

    total = sum(i.harga * keranjang[str(i.id)] for i in items)
    pesanan = Pesanan.objects.create(nama=nama, meja=int(meja), total=total)
    for i in items:
        DetailPesanan.objects.create(pesanan=pesanan, menu=i, jumlah=keranjang[str(i.id)])

    request.session['pesanan_id'] = pesanan.id
    del request.session['keranjang']
    return redirect('bayar')

# Pembayaran simulasi: dibuka = tampil tagihan, diklik = ditandai lunas
def bayar(request):
    pesanan = get_object_or_404(Pesanan, id=request.session.get('pesanan_id'))
    if request.method == 'POST':
        pesanan.lunas = True
        pesanan.save()
        return redirect('selesai')
    return render(request, 'menu/bayar.html', {'pesanan': pesanan})

# Halaman terima kasih
def selesai(request):
    pesanan = get_object_or_404(Pesanan, id=request.session.get('pesanan_id'))
    return render(request, 'menu/sukses.html', {'pesanan': pesanan})