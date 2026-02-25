# financeiro/admin.py
from django.contrib import admin
from .models import Transacao

@admin.register(Transacao)
class TransacaoAdmin(admin.ModelAdmin):
    list_display = ('descricao', 'tipo', 'valor', 'usuario', 'data')
    list_filter = ('tipo', 'data')
    search_fields = ('descricao',)
