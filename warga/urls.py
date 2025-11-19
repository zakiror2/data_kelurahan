from django.urls import path
from .views import (
    WargaListView, WargaDetailView, WargaCreateView, WargaUpdateView, WargaDeleteView,
    PengaduanListView, PengaduanCreateView, PengaduanUpdateView, PengaduanDeleteView
)

urlpatterns = [
    path('warga/', WargaListView.as_view(), name='warga-list'),
    path('warga/tambah/', WargaCreateView.as_view(), name='warga-tambah'),
    path('warga/<int:pk>/', WargaDetailView.as_view(), name='warga-detail'),
    path('warga/ubah/<int:pk>/', WargaUpdateView.as_view(), name='warga-ubah'),
    path('warga/hapus/<int:pk>/', WargaDeleteView.as_view(), name='warga-hapus'),

    path('pengaduan/', PengaduanListView.as_view(), name='pengaduan-list'),
    path('pengaduan/tambah/', PengaduanCreateView.as_view(), name='pengaduan-tambah'),
    path('pengaduan/ubah/<int:pk>/', PengaduanUpdateView.as_view(), name='pengaduan-ubah'),
    path('pengaduan/hapus/<int:pk>/', PengaduanDeleteView.as_view(), name='pengaduan-hapus'),
]
