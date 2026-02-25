# financeiro/models.py
from django.db import models
from django.contrib.auth.models import User

class Transacao(models.Model):
    descricao = models.CharField(max_length=100)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    tipo = models.CharField(max_length=10, choices=[('Entrada','Entrada'), ('Saída','Saída')])
    data = models.DateTimeField(auto_now_add=True)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.descricao} - {self.tipo} - R$ {self.valor}"
