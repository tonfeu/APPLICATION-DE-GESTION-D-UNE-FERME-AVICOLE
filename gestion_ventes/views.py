from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from django.views.decorators.http import require_POST
from django.http import JsonResponse
from django.http import HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from .models import Facture, FactureProduct, Client
from manageprod.models import Pretavendre
from django.db import transaction
import logging
from .forms import ClientForm
from django.views.decorators.http import require_POST

@csrf_exempt
def get_client_details(request):
    client_id = request.GET.get('id')
    client = get_object_or_404(Client, pk=client_id)
    data = {
        'id': client.pk,
        'nom': client.nom,
        'prenom': client.prenom,
        'adresse_ville': client.adresse_ville,
        'adresse_quartier': client.adresse_quartier,
        'contact_whatsapp': client.contact_whatsapp,
        'type_client': client.type_client,
    }
    return JsonResponse(data)

@csrf_exempt
def edit_client(request):
    if request.method == 'POST':
        client_id = request.POST.get('id')
        client = get_object_or_404(Client, pk=client_id)
        client.nom = request.POST.get('nom')
        client.prenom = request.POST.get('prenom')
        client.adresse_ville = request.POST.get('adresse_ville')
        client.adresse_quartier = request.POST.get('adresse_quartier')
        client.contact_whatsapp = request.POST.get('contact_whatsapp')
        client.type_client = request.POST.get('type_client')
        client.save()
        data = {
            'success': True,
            'client': {
                'id': client.pk,
                'nom': client.nom,
                'prenom': client.prenom,
                'adresse_ville': client.adresse_ville,
                'adresse_quartier': client.adresse_quartier,
                'contact_whatsapp': client.contact_whatsapp,
                'get_type_client_display': client.get_type_client_display()
            }
        }
        return JsonResponse(data)
    return JsonResponse({'success': False})


@csrf_exempt
def delete_clients(request):
    if request.method == 'POST':
        ids = request.POST.getlist('ids[]')
        Client.objects.filter(pk__in=ids).delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})
def create_client(request):
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            form.save()
            return JsonResponse({'status': 'success'})
        else:
            return JsonResponse({'status': 'error', 'errors': form.errors})

    form = ClientForm()
    return render(request, 'gestion_ventes/create_client.html', {'form': form})

def list_clients(request):
    clients = Client.objects.all()
    return render(request, 'gestion_ventes/list_clients.html', {'clients': clients})


# Create your views here.
def acceuil(request):
    return render(request, 'gestion_ventes/acceuil.html')

def pretavendre_list(request):
    pretavendre_items = Pretavendre.objects.all()
    return render(request, 'gestion_ventes/pretavendre_list.html', {'pretavendre_items': pretavendre_items})

def supprimer_facture(request, facture_id):
    facture = get_object_or_404(Facture, pk=facture_id)

    if request.method == 'POST':
        facture.delete()
        messages.success(request, f'La facture de {facture.client.nom} {facture.client.prenom} a été supprimée avec succès.')
        return redirect('invoice_history')

    context = {
        'facture': facture,
    }
    return render(request, 'gestion_ventes/supprimer_facture.html', context)

def changer_etat_credit(request, pk):
    facture = get_object_or_404(Facture, pk=pk)
    if request.method == 'POST':
        facture.credit = False
        facture.save()
        return redirect('credits_contractes')
def supprimer_facture(request, pk):
    facture = get_object_or_404(Facture, pk=pk)
    if request.method == 'POST':
        facture.delete()
        return redirect('historique_facture')
    return render(request, 'gestion_ventes/supprimer_facture.html', {'facture': facture})

def credits_contractes(request):
    unpaid_invoices = Facture.objects.filter(credit=True).order_by('-facture_date_time')
    context = {'invoices': unpaid_invoices}
    return render(request, 'gestion_ventes/credits_contractes.html', context)

logger = logging.getLogger(__name__)
def create_facture(request):
    if request.method == 'POST':
        errors = []
        logger.debug(f"POST data: {request.POST}")
        try:
            with transaction.atomic():
                client_id = request.POST.get('client')
                if not Client.objects.filter(pk=client_id).exists():
                    messages.error(request, "Le client sélectionné n'existe pas.")
                    return redirect('create_facture')

                client = Client.objects.get(pk=client_id)
                total = request.POST.get('total')
                credit = request.POST.get('paid') == 'True'
                facture = Facture.objects.create(client=client, total=total, credit=credit)

                for key in request.POST:
                    if key.startswith('produit-'):
                        produit_id = request.POST.get(key)
                        if not Pretavendre.objects.filter(pk=produit_id).exists():
                            messages.error(request, f"Un produit sélectionné n'existe pas (ID: {produit_id}).")
                            transaction.set_rollback(True)
                            return redirect('create_facture')

                        produit = Pretavendre.objects.get(pk=produit_id)
                        quantity = int(request.POST.get(f'qty-{key.split("-")[-1]}'))
                        price = request.POST.get(f'unit-{key.split("-")[-1]}')
                        total_line = request.POST.get(f'total-a-{key.split("-")[-1]}')

                        # Vérifier si la quantité en stock est suffisante
                        if produit.quantite < quantity:
                            errors.append(f"Quantité insuffisante pour le produit: {produit}.")
                            continue

                        # Créer l'objet FactureProduct
                        FactureProduct.objects.create(
                            facture=facture,
                            produit=produit,
                            quantity_achat=quantity,
                            price_finich=price,
                            total_a=total_line
                        )

                        # Mettre à jour la quantité en stock du produit
                        produit.quantite -= quantity
                        produit.save()

                if errors:
                    for error in errors:
                        messages.error(request, error)
                    transaction.set_rollback(True)
                    return redirect('create_facture')
                messages.success(request, "Facture créée avec succès.")
                return redirect('create_facture')


        except Exception as e:

            messages.error(request, f"Une erreur s'est produite: {str(e)}")

            transaction.set_rollback(True)

            return redirect('create_facture')


    else:
        clients = Client.objects.all()
        produits = Pretavendre.objects.all()
        context = {
            'clients': clients,
            'produits': produits,
        }
        return render(request, 'gestion_ventes/create_facture.html', context)

def imprimer_facture(request, facture_id):
    facture = get_object_or_404(Facture, pk=facture_id)

    # Ici, vous pouvez personnaliser le contenu de la facture en fonction de vos besoins
    context = {
        'facture': facture,
        'produits': facture.factureproduct_set.all()  # Liste des produits associés à la facture
    }

    return render(request, 'gestion_ventes/imprimer_facture.html', context)

def facture_list(request):
    factures = Facture.objects.all()
    context = {
        'factures': factures,
    }
    return render(request, 'gestion_ventes/facture_list.html', context)

def invoice_history(request):
    all_invoices = Facture.objects.all().order_by('-facture_date_time')
    return render(request, 'gestion_ventes/invoice_history.html', {'invoices': all_invoices})
