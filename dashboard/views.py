# dashboard/views.py

from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.db.models import Sum
from .models import Transacao


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Usuário ou senha incorretos.')

    return render(request, 'dashboard/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def home(request):
    transacoes = Transacao.objects.filter(usuario=request.user).order_by('-data')

    # filtros
    tipo_filtro = request.GET.get('tipo', 'Todos')
    data_inicio = request.GET.get('data_inicio')
    data_fim = request.GET.get('data_fim')

    if tipo_filtro and tipo_filtro != 'Todos':
        transacoes = transacoes.filter(tipo=tipo_filtro)
    if data_inicio:
        transacoes = transacoes.filter(data__date__gte=data_inicio)
    if data_fim:
        transacoes = transacoes.filter(data__date__lte=data_fim)

    total_entradas = transacoes.filter(tipo='Entrada').aggregate(Sum('valor'))['valor__sum'] or Decimal('0')
    total_saidas = transacoes.filter(tipo='Saída').aggregate(Sum('valor'))['valor__sum'] or Decimal('0')
    saldo = total_entradas - total_saidas

    if request.method == 'POST':
        descricao = request.POST.get('descricao')
        valor_raw = request.POST.get('valor')
        tipo = request.POST.get('tipo')

        if not descricao or not valor_raw or not tipo:
            messages.error(request, 'Preencha todos os campos antes de adicionar.')
            return redirect('home')

        try:
            valor = Decimal(valor_raw)
        except Exception:
            messages.error(request, 'Valor inválido.')
            return redirect('home')

        Transacao.objects.create(
            descricao=descricao,
            valor=valor,
            tipo=tipo,
            usuario=request.user
        )

        messages.success(request, 'Transação adicionada com sucesso!')
        return redirect('home')

    context = {
        'transacoes': transacoes,
        'saldo': f"{saldo:.2f}",
        'total_entradas': float(total_entradas),
        'total_saidas': float(total_saidas),
        'tipo_filtro': tipo_filtro,
        'data_inicio': data_inicio or '',
        'data_fim': data_fim or '',
    }

    return render(request, 'dashboard/home.html', context)


@login_required
def editar_transacao(request, id):
    transacao = get_object_or_404(Transacao, id=id, usuario=request.user)

    if request.method == 'POST':
        descricao = request.POST.get('descricao')
        valor_raw = request.POST.get('valor')
        tipo = request.POST.get('tipo')

        if not descricao or not valor_raw or not tipo:
            messages.error(request, 'Preencha todos os campos.')
            return redirect('editar_transacao', id=id)

        try:
            valor = Decimal(valor_raw)
        except Exception:
            messages.error(request, 'Valor inválido.')
            return redirect('editar_transacao', id=id)

        transacao.descricao = descricao
        transacao.valor = valor
        transacao.tipo = tipo
        transacao.save()

        messages.success(request, 'Transação atualizada com sucesso!')
        return redirect('home')

    context = {'transacao': transacao}
    return render(request, 'dashboard/editar.html', context)


@login_required
def deletar_transacao(request, id):
    transacao = get_object_or_404(Transacao, id=id, usuario=request.user)
    transacao.delete()
    messages.success(request, 'Transação excluída com sucesso!')
    return redirect('home')