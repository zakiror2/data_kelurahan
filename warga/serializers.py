from rest_framework import serializers
from .models import Warga, Pengaduan

class PengaduanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pengaduan
        fields = '__all__'

class WargaSerializer(serializers.ModelSerializer):
    pengaduan = PengaduanSerializer(many=True, read_only=True)

    class Meta:
        model = Warga
        fields = '__all__'
