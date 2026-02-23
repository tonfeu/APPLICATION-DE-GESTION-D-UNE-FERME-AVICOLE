from django.shortcuts import render, get_object_or_404, redirect
from .models import ProduitStock, UniteDeMesure, CategorieProduitStock
from .forms import ProduitStockForm, UniteDeMesureForm, CategorieStockForm
from django.http import JsonResponse
from django.template.loader import render_to_string
from django.views.decorators.http import require_POST, require_GET

def stock_list(request):
    stocks = ProduitStock.objects.all()
    categories = CategorieProduitStock.objects.all()
    unites = UniteDeMesure.objects.all()
    stock_form = ProduitStockForm()
    categorie_form = CategorieStockForm()
    unite_form = UniteDeMesureForm()
    context = {
        'stocks': stocks,
        'categories': categories,
        'unites': unites,
        'stock_form': stock_form,
        'categorie_form': categorie_form,
        'unite_form': unite_form,
    }
    return render(request, 'achat_approvisionnement/stock_list.html', context)

def add_stock(request):
    if request.method == 'POST':
        form = ProduitStockForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('stock_list')
    else:
        form = ProduitStockForm()
    return render(request, 'stock_register.html', {'form': form})


def add_unite(request):
    if request.method == 'POST':
        form = UniteDeMesureForm(request.POST)
        if form.is_valid():
            form.save()
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                unites = UniteDeMesure.objects.all()
                html = render_to_string('achat_approvisionnement/unite_table.html', {'unites': unites})
                return JsonResponse({'form': html}, status=200)
            return redirect('stock_list')
        else:
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'error': form.errors}, status=400)
    return redirect('stock_list')

def add_categorie(request):
    if request.method == 'POST':
        form = CategorieStockForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('stock_list')
    else:
        form = CategorieStockForm()
    return redirect('stock_list')


def acceuil(request):
    return render(request, 'achat_approvisionnement/acceuil.html')