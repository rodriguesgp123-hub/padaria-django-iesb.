from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Produto, Pedido, ItemPedido

def inicio(request):
    produtos = Produto.objects.filter(disponivel=True).order_by("nome")
    return render(request, "loja/inicio.html", {"produtos": produtos})

def pedido(request):
    if request.method == "POST":
        nome = request.POST.get("nome", "").strip()
        telefone = request.POST.get("telefone", "").strip()
        endereco = request.POST.get("endereco", "").strip()
        produto_id = request.POST.get("produto")
        quantidade = request.POST.get("quantidade", "1")
        if not (nome and telefone and endereco and produto_id):
            messages.error(request, "Preencha todos os campos do pedido.")
            return redirect("inicio")
        try:
            quantidade = max(1, int(quantidade))
            produto = Produto.objects.get(pk=produto_id, disponivel=True)
        except (ValueError, Produto.DoesNotExist):
            messages.error(request, "Produto ou quantidade inválidos.")
            return redirect("inicio")
        novo = Pedido.objects.create(cliente=nome, telefone=telefone, endereco=endereco)
        ItemPedido.objects.create(pedido=novo, produto=produto, quantidade=quantidade)
        messages.success(request, f"Pedido #{novo.id} recebido. A padaria entrará em contato.")
        return redirect("inicio")
    return redirect("inicio")
