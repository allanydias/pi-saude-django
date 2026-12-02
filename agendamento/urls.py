from django.urls import path
from django.views.generic import RedirectView
from . import views

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='escolher_profissional', permanent=False)),
    path('profissionais/', views.escolher_profissional, name='escolher_profissional'),
]
