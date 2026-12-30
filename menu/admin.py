from django.contrib import admin
from .models import MenuItem, Pesanan, DetailPesanan

class DetailInline(admin.TabularInline):
    model = DetailPesanan
    extra = 0

class PesananAdmin(admin.ModelAdmin):
    list_display = ['nama', 'meja', 'total', 'lunas', 'dibuat']
    inlines = [DetailInline]

admin.site.register(MenuItem)
admin.site.register(Pesanan, PesananAdmin)