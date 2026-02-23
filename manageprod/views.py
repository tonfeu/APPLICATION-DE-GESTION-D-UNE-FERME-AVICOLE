from django.shortcuts import render, get_object_or_404, redirect
from django.utils.timezone import now
from gestion_sanitaire.forms import HistoriqueVaccinTraitementForm, VisiteVeterinaireForm
from gestion_sanitaire.models import HistoriqueVaccinTraitement, VisiteVeterinaire
from .forms import EnclosForm, GroupepouForm, PonteForm, EclosionForm, MortaliteForm, CroissanceForm, ConsommationForm, ActquotForm, ProduitsForm, CategoriesForm, PretavendreForm
from .models import Enclos, Groupepou, Ponte, Eclosion, Mortalite, Croissance, Actquot, Produits, Categories, Pretavendre, Pretavendre, Consommation
from achat_approvisionnement.models import ProduitStock, UniteDeMesure
from datetime import datetime
from django.db.models import Sum
from django.db.models import Count
from django.forms import modelformset_factory
from django.utils import timezone
from django.views.decorators.http import require_POST
from django.http import JsonResponse
from django.http import HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from django.db.models import Avg, Count
from datetime import timedelta
from django.utils import timezone


# Create your views here.

# def acceuil(request):
#     return render(request, 'manageprod/acceuil.html')
#




def liste_enclos(request):
    enclos_list = Enclos.objects.all().order_by('-id').prefetch_related('groupepou')
    return render(request, 'manageprod/liste_enclos.html', {'enclos_list': enclos_list})

def creer_enclos(request):
    if request.method == 'POST':
        form = EnclosForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_enclos')
    else:
        form = EnclosForm()
    return render(request, 'manageprod/enclos_register.html', {'form': form})
def supprimer_enclos(request):
    if request.method == 'POST':
        selected_enclos_ids = request.POST.getlist('selected_enclos')
        if selected_enclos_ids:
            Enclos.objects.filter(id__in=selected_enclos_ids).delete()
            return redirect('liste_enclos')
        else:
            return HttpResponseBadRequest("Aucun enclos sélectionné pour la suppression.")
    return HttpResponseBadRequest("Requête invalide.")
def modifier_enclos(request):
    if request.method == 'POST':
        enclos_id = request.POST.get('id')
        enclos = get_object_or_404(Enclos, id=enclos_id)
        form = EnclosForm(request.POST, instance=enclos)
        if form.is_valid():
            form.save()
            return redirect('liste_enclos')
    return redirect('liste_enclos')
def groupepou_create(request):
    if request.method == 'POST':
        form = GroupepouForm(request.POST)
        if form.is_valid():
            groupepou = form.save()
            # Rediriger vers une vue de confirmation ou une autre page après l'enregistrement
            return redirect('liste_groupepou')  # Remplacez 'groupepou_list' par le nom de votre vue de liste
    else:
        form = GroupepouForm()

    return render(request, 'manageprod/groupepou_create.html', {'form': form})
def liste_groupepou(request):
    groupepou_list = Groupepou.objects.all().order_by('-id')
    return render(request, 'manageprod/liste_groupepou.html', {'groupepou_list': groupepou_list})

def journalisation(request):
    if request.method == 'POST':
        date = request.POST.get('date')
        groupepou_id = request.POST.get('groupepou')

        if not groupepou_id:
            messages.error(request, "Veuillez choisir un groupe de poule.")
            return redirect('journalisation')

        groupepou = Groupepou.objects.get(id=groupepou_id)

        ponte_form = PonteForm(request.POST, prefix="ponte")
        eclosion_form = EclosionForm(request.POST, prefix="eclosion")
        mortalite_form = MortaliteForm(request.POST, prefix="mortalite")
        croissance_form = CroissanceForm(request.POST, prefix="croissance")
        actquot_form = ActquotForm(request.POST, prefix="actquot")
        historiqueVaccinTraitement_form = HistoriqueVaccinTraitementForm(request.POST, prefix="historiqueVaccinTraitement")
        visiteVeterinaire_form = VisiteVeterinaireForm(request.POST, prefix="visiteVeterinaire")

        existing_entries = {
            'ponte': Ponte.objects.filter(date=date, groupepou=groupepou).exists(),
            'eclosion': Eclosion.objects.filter(date=date, groupepou=groupepou).exists(),
            'mortalite': Mortalite.objects.filter(date=date, groupepou=groupepou).exists(),
            'croissance': Croissance.objects.filter(date=date, groupepou=groupepou).exists(),
            'actquot': Actquot.objects.filter(date=date, groupepou=groupepou).exists(),
            'historiqueVaccinTraitement': HistoriqueVaccinTraitement.objects.filter(date=date,
                                                                                    groupepou=groupepou).exists(),
            'visiteVeterinaire': VisiteVeterinaire.objects.filter(date=date,
                                                                    groupepou=groupepou).exists()
        }

        if (ponte_form.is_valid() and ponte_form.has_changed() and existing_entries['ponte']) or \
            (eclosion_form.is_valid() and eclosion_form.has_changed() and existing_entries['eclosion']) or \
            (mortalite_form.is_valid() and mortalite_form.has_changed() and existing_entries['mortalite']) or \
            (croissance_form.is_valid() and croissance_form.has_changed() and existing_entries['croissance']) or \
            (actquot_form.is_valid() and actquot_form.has_changed() and existing_entries['actquot']) or \
            (historiqueVaccinTraitement_form.is_valid() and historiqueVaccinTraitement_form.has_changed() and existing_entries['historiqueVaccinTraitement']) or \
            (visiteVeterinaire_form.is_valid() and visiteVeterinaire_form.has_changed() and existing_entries['visiteVeterinaire']):

            return render(request, 'manageprod/confirmation.html', {
                'date': date,
                'groupepou_id': groupepou_id,
                'existing_entries': existing_entries,
                'ponte_form': ponte_form,
                'eclosion_form': eclosion_form,
                'mortalite_form': mortalite_form,
                'croissance_form': croissance_form,
                'actquot_form': actquot_form,
                'historiqueVaccinTraitement_form': historiqueVaccinTraitement_form,
                'visiteVeterinaire_form': visiteVeterinaire_form,
            })

            # Create or replace entries as needed
        if ponte_form.is_valid() and ponte_form.has_changed():
            Ponte.objects.create(date=date, nombre=ponte_form.cleaned_data['nombre'], groupepou=groupepou)
            messages.success(request, "Ponte enregistrée avec succès.")

        if eclosion_form.is_valid() and eclosion_form.has_changed():
            Eclosion.objects.create(date=date, quantite=eclosion_form.cleaned_data['quantite'],
                                    nombremalades=eclosion_form.cleaned_data['nombremalades'],
                                    nombremorts=eclosion_form.cleaned_data['nombremorts'], groupepou=groupepou)
            messages.success(request, "Éclosion enregistrée avec succès.")
        if mortalite_form.is_valid() and mortalite_form.has_changed():
            Mortalite.objects.create(date=date, nombre=mortalite_form.cleaned_data['nombre'],
                                     raison=mortalite_form.cleaned_data['raison'],
                                     mesures=mortalite_form.cleaned_data['mesures'], groupepou=groupepou)
            messages.success(request, "Mortalité enregistrée avec succès.")

        if croissance_form.is_valid() and croissance_form.has_changed():
            Croissance.objects.create(date=date, poidsmoyen=croissance_form.cleaned_data['poidsmoyen'],
                                      observations=croissance_form.cleaned_data['observations'], groupepou=groupepou)
            messages.success(request, "Croissance enregistrée avec succès.")
        if actquot_form.is_valid() and actquot_form.has_changed():
            Actquot.objects.create(date=date, activitesEffectuees=actquot_form.cleaned_data['activitesEffectuees'],
                                   groupepou=groupepou)
            messages.success(request, "Activités quotidiennes enregistrées avec succès.")
        if historiqueVaccinTraitement_form.is_valid() and historiqueVaccinTraitement_form.has_changed():
            HistoriqueVaccinTraitement.objects.create(date=date,
                                                      type=historiqueVaccinTraitement_form.cleaned_data['type'],
                                                      nom=historiqueVaccinTraitement_form.cleaned_data['nom'],
                                                      description=historiqueVaccinTraitement_form.cleaned_data[
                                                          'description'],
                                                      groupepou=groupepou)
            messages.success(request, "Historique de vaccin ou traitement enregistré avec succès.")

        if visiteVeterinaire_form.is_valid() and visiteVeterinaire_form.has_changed():
            VisiteVeterinaire.objects.create(date=date, veterinaire=visiteVeterinaire_form.cleaned_data['veterinaire'],
                                             observations=visiteVeterinaire_form.cleaned_data['observations'],
                                             groupepou=groupepou)
            messages.success(request, "Visite vétérinaire enregistrée avec succès.")

        for stock in ProduitStock.objects.all():
            if f"stock_{stock.id}" in request.POST:
                quantite = request.POST.get(f"quantite_{stock.id}")
                unite_id = request.POST.get(f"unite_{stock.id}")
                commentaire = request.POST.get(f"commentaire_{stock.id}")
                try:
                    unite = UniteDeMesure.objects.get(id=unite_id)
                except UniteDeMesure.DoesNotExist:
                    messages.error(request, f"L'unité de mesure avec l'ID {unite_id} n'existe pas.")
                    continue

                Consommation.objects.create(date=date, stock=stock, quantite=quantite, unite=unite,
                                            commentaire=commentaire, groupepou=groupepou)
                messages.success(request, f"Consommation de {stock.nom} enregistrée avec succès.")

        return redirect('journalisation')


    else:
        stocks = ProduitStock.objects.all()
        ponte_form = PonteForm(prefix="ponte")
        eclosion_form = EclosionForm(prefix="eclosion")
        mortalite_form = MortaliteForm(prefix="mortalite")
        croissance_form = CroissanceForm(prefix="croissance")
        actquot_form = ActquotForm(prefix="actquot")
        historiqueVaccinTraitement_form = HistoriqueVaccinTraitementForm(prefix="historiqueVaccinTraitement")
        visiteVeterinaire_form = VisiteVeterinaireForm(prefix="visiteVeterinaire")

    groupes = Groupepou.objects.all()
    today_date = timezone.now().date()

    return render(request, 'manageprod/journalisation.html', {
        'groupes': groupes,
        'today_date': today_date,
        'stocks': stocks,
        'ponte_form': ponte_form,
        'eclosion_form': eclosion_form,
        'mortalite_form': mortalite_form,
        'croissance_form': croissance_form,
        'actquot_form': actquot_form,
        'historiqueVaccinTraitement_form': historiqueVaccinTraitement_form,
        'visiteVeterinaire_form': visiteVeterinaire_form,
    })

def journal_detail(request):
    if request.method == 'POST':
        date = request.POST.get('date')
        if not date:
            return render(request, 'manageprod/journal_detail.html', {
                'error': 'Veuillez fournir une date valide.',
            })
        # Conversion de la date en objet datetime
        try:
            date_obj = timezone.datetime.strptime(date, "%Y-%m-%d").date()
        except ValueError:
            return render(request, 'manageprod/journal_detail.html', {
                'error': 'Le format de la date est invalide.',
            })
        # Fetch data for all groups based on the date
        pontes = Ponte.objects.filter(date=date_obj).select_related('groupepou')
        eclosions = Eclosion.objects.filter(date=date_obj).select_related('groupepou')
        mortalites = Mortalite.objects.filter(date=date_obj).select_related('groupepou')
        croissances = Croissance.objects.filter(date=date_obj).select_related('groupepou')
        actquots = Actquot.objects.filter(date=date_obj).select_related('groupepou')
        consommations = Consommation.objects.filter(date=date_obj).select_related('stock', 'unite')
        historique_vaccin_traitements = HistoriqueVaccinTraitement.objects.filter(date=date_obj).select_related(
            'groupepou')
        visite_veterinaires = VisiteVeterinaire.objects.filter(date=date_obj).select_related('groupepou')

        # Organize data by group
        grouped_ponte = {}
        for ponte in pontes:
            groupe = ponte.groupepou.indicatif
            if groupe not in grouped_ponte:
                grouped_ponte[groupe] = []
            grouped_ponte[groupe].append(ponte)

        grouped_eclosion = {}
        for eclosion in eclosions:
            groupe = eclosion.groupepou.indicatif
            if groupe not in grouped_eclosion:
                grouped_eclosion[groupe] = []
            grouped_eclosion[groupe].append(eclosion)

        grouped_mortalite = {}
        for mortalite in mortalites:
            groupe = mortalite.groupepou.indicatif
            if groupe not in grouped_mortalite:
                grouped_mortalite[groupe] = []
            grouped_mortalite[groupe].append(mortalite)

        grouped_croissance = {}
        for croissance in croissances:
            groupe = croissance.groupepou.indicatif
            if groupe not in grouped_croissance:
                grouped_croissance[groupe] = []
            grouped_croissance[groupe].append(croissance)

        grouped_actquot = {}
        for actquot in actquots:
            groupe = actquot.groupepou.indicatif
            if groupe not in grouped_actquot:
                grouped_actquot[groupe] = []
            grouped_actquot[groupe].append(actquot)

        grouped_historique_vaccin_traitement = {}
        for historique in historique_vaccin_traitements:
            groupe = historique.groupepou.indicatif
            if groupe not in grouped_historique_vaccin_traitement:
                grouped_historique_vaccin_traitement[groupe] = []
            grouped_historique_vaccin_traitement[groupe].append(historique)

        grouped_visite_veterinaire = {}
        for visite in visite_veterinaires:
            groupe = visite.groupepou.indicatif
            if groupe not in grouped_visite_veterinaire:
                grouped_visite_veterinaire[groupe] = []
            grouped_visite_veterinaire[groupe].append(visite)

        # Sum the consumption quantities for each product in stock
        summed_consommations = consommations.values('stock__nom', 'unite__nom').annotate(total_quantite=Sum('quantite'))

        context = {
            'date_str': format_date(date_obj),
            'grouped_ponte': grouped_ponte,
            'grouped_eclosion': grouped_eclosion,
            'grouped_mortalite': grouped_mortalite,
            'grouped_croissance': grouped_croissance,
            'grouped_actquot': grouped_actquot,
            'grouped_historique_vaccin_traitement': grouped_historique_vaccin_traitement,
            'grouped_visite_veterinaire': grouped_visite_veterinaire,
            'summed_consommations': summed_consommations,
        }
        return render(request, 'manageprod/journal_detail.html', context)
    return render(request, 'manageprod/journal_detail.html')

def tableau_bord(request):
    # Nombre total d'enclos
    enclos_count = Groupepou.objects.count()

    # Nombre total de groupes de poules
    groupepou_count = Groupepou.objects.count()

    # Dates et quantités pour la ponte et l'éclosion
    hatch_egg_dates = list(Ponte.objects.values_list('date', flat=True).distinct())
    hatch_quantities = list(Eclosion.objects.values_list('quantite', flat=True))
    egg_quantities = list(Ponte.objects.values_list('nombre', flat=True))

    # Dates et poids moyens pour la croissance
    growth_dates = list(Croissance.objects.values_list('date', flat=True).distinct())
    growth_weights = list(Croissance.objects.values_list('poidsmoyen', flat=True))

    context = {
        'enclos_count': enclos_count,
        'groupepou_count': groupepou_count,
        'hatch_egg_dates': hatch_egg_dates,
        'hatch_quantities': hatch_quantities,
        'egg_quantities': egg_quantities,
        'growth_dates': growth_dates,
        'growth_weights': growth_weights,
    }

    return render(request, 'manageprod/acceuil.html', context)



def format_date(date):
    jours_semaine = ['Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi', 'Dimanche']
    mois_annee = ['Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin', 'Juillet', 'Août', 'Septembre', 'Octobre',
                  'Novembre', 'Décembre']


    jour_semaine = jours_semaine[date.weekday()]
    jour = date.day
    mois = mois_annee[date.month - 1]
    annee = date.year

    return f"{jour_semaine}, {jour} {mois} {annee}"


def journal_list(request):
    return render(request, 'manageprod/journal_list.html')



def get_unite(request):
    stock_id = request.GET.get('stock_id')
    if stock_id:
        try:
            stock = ProduitStock.objects.get(id=stock_id)
            unite = stock.unite.abbreviation  # Assurez-vous que `unite` est un attribut de `Stock`
            return JsonResponse({'unite': unite})
        except ProduitStock.DoesNotExist:
            return JsonResponse({'error': 'Stock not found'}, status=404)
    return JsonResponse({'error': 'Invalid request'}, status=400)
def categorie_produit_list(request):
    product_form = ProduitsForm(prefix='product')
    subcategory_form = CategoriesForm(prefix='subcategory')

    if request.method == 'POST':
        if 'add_product' in request.POST:
            product_form = ProduitsForm(request.POST, prefix='product')
            if product_form.is_valid():
                product_form.save()
                return redirect('categorie_produit_list')
        elif 'add_subcategory' in request.POST:
            subcategory_form = CategoriesForm(request.POST, prefix='subcategory')
            if subcategory_form.is_valid():
                subcategory_form.save()
                return redirect('categorie_produit_list')

    products = Produits.objects.all()
    subcategories = Categories.objects.all()

    subcategories_by_product = {}
    for subcategory in subcategories:
        if subcategory.produit not in subcategories_by_product:
            subcategories_by_product[subcategory.produit] = []
        subcategories_by_product[subcategory.produit].append(subcategory)

    return render(request, 'manageprod/categorie_produit_list.html', {
        'products': products,
        'subcategories_by_product': subcategories_by_product,
        'product_form': product_form,
        'subcategory_form': subcategory_form,
    })

def edit_product(request, product_id):
    product = get_object_or_404(Produits, id=product_id)
    form = ProduitsForm(request.POST or None, instance=product)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return JsonResponse({'success': True})

    return render(request, 'manageprod/edit_product_modal.html', {'form': form})

def edit_subcategory(request, subcategory_id):
    subcategory = get_object_or_404(Categories, id=subcategory_id)
    form = CategoriesForm(request.POST or None, instance=subcategory)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return JsonResponse({'success': True})

    return render(request, 'manageprod/edit_subcategory_modal.html', {'form': form})

def delete_product(request, product_id):
    product = get_object_or_404(Produits, id=product_id)
    product.delete()
    return JsonResponse({'success': True})

def delete_subcategory(request, subcategory_id):
    subcategory = get_object_or_404(Categories, id=subcategory_id)
    subcategory.delete()
    return JsonResponse({'success': True})

def get_produit_or_categorie(item):
    return item.produit.nom if item.produit else item.categorie.nom

def pretavendre_list(request):
    pretavendre_items = Pretavendre.objects.all()
    return render(request, 'manageprod/pretavendre_list.html', {'pretavendre_items': pretavendre_items})

def pretavendre_create(request):
    if request.method == 'POST':
        form = PretavendreForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('Ppretavendre_list')
    else:
        form = PretavendreForm()
    return render(request, 'manageprod/pretavendre_form.html', {'form': form})

def pretavendre_updateAll(request, pk):
    pretavendre_item = get_object_or_404(Pretavendre, pk=pk)
    if request.method == 'POST' and 'quantite' in request.POST:
        form = PretavendreForm(request.POST, instance=pretavendre_item)
        if form.is_valid():
            form.save()
            print("Form saved successfully.")
            return redirect('Ppretavendre_list')
        else:
            print("Form is not valid:", form.errors)
    else:
        form = PretavendreForm(instance=pretavendre_item)

    return render(request, 'manageprod/pretavendre_form.html', {'form': form})

def pretavendre_update(request, pk):
    pretavendre_item = get_object_or_404(Pretavendre, pk=pk)
    if request.method == 'POST' and 'quantite' in request.POST:
        quantite = request.POST.get('quantite')
        if quantite:
            pretavendre_item.quantite = quantite
            pretavendre_item.save()
            return JsonResponse({'status': 'success'})
        else:
            return JsonResponse({'status': 'error', 'message': 'Invalid quantity'})
    return JsonResponse({'status': 'error', 'message': 'Invalid request'})
def join_acquisition(request):
    if request.method == 'POST':
        groupepou_id = request.POST.get('groupepou_id')
        nombremale = int(request.POST.get('nombremale'))
        nombrefemele = int(request.POST.get('nombrefemele'))

        groupepou = get_object_or_404(Groupepou, id=groupepou_id)
        groupepou.nombremale += nombremale
        groupepou.nombrefemele += nombrefemele
        groupepou.save()

        return JsonResponse(
            {'success': True, 'new_nombremale': groupepou.nombremale, 'new_nombrefemele': groupepou.nombrefemele})

    return JsonResponse({'success': False}, status=400)


@require_POST
def delete_selected_pretavendre(request):
    ids = request.POST.getlist('ids[]')
    if ids:
        Pretavendre.objects.filter(id__in=ids).delete()
    return redirect('Ppretavendre_list')