from django.shortcuts import render
from .models import Profissional


def escolher_profissional(request):
    profissionais = Profissional.objects.select_related('hospital').order_by('distancia_km')
    return render(request, 'agendamento/escolher_profissional.html', {
        'profissionais': profissionais,
    })
