from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from menu import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('tambah/<int:item_id>/', views.tambah, name='tambah'),
    path('kurangi/<int:item_id>/', views.kurangi, name='kurangi'),
    path('hapus/<int:item_id>/', views.hapus, name='hapus'),
    path('keranjang/', views.lihat_keranjang, name='keranjang'),
    path('pesan/', views.pesan, name='pesan'),
    path('bayar/', views.bayar, name='bayar'),
    path('selesai/', views.selesai, name='selesai'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)