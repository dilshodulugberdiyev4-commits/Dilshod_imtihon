from django.shortcuts import render
from .models import Telefon

def index(request):
    telefonlar = Telefon.objects.all()

    birinchi_telefon = telefonlar.first()

    context = {
        'telefon': birinchi_telefon,
        'barcha_telefonlar': telefonlar[:3],
    }
    return render(request, 'index.html', context)