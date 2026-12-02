from django.db import models


class Hospital(models.Model):
    nome = models.CharField(max_length=120)
    endereco = models.CharField(max_length=200)

    def __str__(self):
        return self.nome


class Profissional(models.Model):
    nome = models.CharField(max_length=120)
    especialidade = models.CharField(max_length=80)
    crm = models.CharField(max_length=20)
    foto = models.ImageField(upload_to='profissionais/', blank=True, null=True)
    distancia_km = models.DecimalField(max_digits=4, decimal_places=1)
    hospital = models.ForeignKey(
        Hospital, on_delete=models.CASCADE, related_name='profissionais'
    )

    class Meta:
        ordering = ['distancia_km']
        verbose_name_plural = 'profissionais'

    def __str__(self):
        return self.nome