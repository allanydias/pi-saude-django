from django.contrib import admin
from .models import Hospital, Profissional


@admin.register(Hospital)
class HospitalAdmin(admin.ModelAdmin):
    list_display = ('nome', 'endereco')


@admin.register(Profissional)
class ProfissionalAdmin(admin.ModelAdmin):
    list_display = ('nome', 'especialidade', 'crm', 'distancia_km', 'hospital')
    list_filter = ('hospital', 'especialidade')
    search_fields = ('nome', 'crm')
