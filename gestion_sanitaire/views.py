
from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse, HttpResponseBadRequest
from manageprod.models import Groupepou
from .models import Veterinaire, CalendrierVaccinTraitement
from .forms import VeterinaireForm, CalendrierForm
from django.http import JsonResponse

from django.views.decorators.csrf import csrf_exempt
from datetime import datetime, timedelta
import json


def calendrier(request):
    form = CalendrierForm()  # Initialiser le formulaire ici
    return render(request, 'gestion_sanitaire/calendrier.html', {'form': form})
def add_event(request):
    if request.method == 'POST':
        form = CalendrierForm(request.POST)
        if form.is_valid():
            form.save()
            return JsonResponse({'message': 'Success'})
        else:
            return JsonResponse({'message': 'Error', 'errors': form.errors}, status=400)
    else:
        form = CalendrierForm()
    return render(request, 'gestion_sanitaire/add_event.html', {'form': form})

def get_events(request):
    events = []
    for event in CalendrierVaccinTraitement.objects.all():
        title = f"{event.nom} - {event.groupe_pou.indicatif}" if event.groupe_pou else f"{event.nom} - Tous les groupes"
        end_date = event.date_fin + timedelta(days=1) if event.date_fin else event.date_debut
        events.append({
            'id': event.id,
            'title': title,
            'start': event.date_debut.strftime('%Y-%m-%d'),
            'end': end_date.strftime('%Y-%m-%d'),
            'description': event.description,
            'type': event.type,
            'groupe_pou': {'id': event.groupe_pou.id,
                           'indicatif': event.groupe_pou.indicatif} if event.groupe_pou else None,
            'className': f'event-{event.type}',
        })
    return JsonResponse(events, safe=False)
@csrf_exempt
def update_event(request):
    if request.method == 'POST':
        event_id = request.POST.get('event_id')
        event = CalendrierVaccinTraitement.objects.get(id=event_id)
        form = CalendrierForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            return JsonResponse({'status': 'success'})
        else:
            return JsonResponse({'status': 'fail', 'errors': form.errors}, status=400)

@csrf_exempt
def delete_event(request):
    if request.method == 'POST':
        event_id = request.POST.get('event_id')
        event = CalendrierVaccinTraitement.objects.get(id=event_id)
        event.delete()
        return JsonResponse({'status': 'success'})

    return JsonResponse({'status': 'fail'}, status=400)

def liste_veto(request):
    veto_list = Veterinaire.objects.all().order_by('-id')
    return render(request, 'gestion_sanitaire/liste_veto.html', {'veto_list': veto_list})

def creer_veto(request):
    if request.method == 'POST':
        form = VeterinaireForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_veto')
    else:
        form = VeterinaireForm()
    return render(request, 'gestion_sanitaire/veto_register.html', {'form': form})
def supprimer_veto(request):
    if request.method == 'POST':
        selected_veto_ids = request.POST.getlist('selected_veto')
        if selected_veto_ids:
            Veterinaire.objects.filter(id__in=selected_veto_ids).delete()
            return redirect('liste_veto')
        else:
            return HttpResponseBadRequest("Aucun veterinaire sélectionné pour la suppression.")
    return HttpResponseBadRequest("Requête invalide.")
def modifier_veto(request):
    if request.method == 'POST':
        veto_id = request.POST.get('id')
        veto = get_object_or_404(Veterinaire, id=veto_id)
        form = VeterinaireForm(request.POST, instance=veto)
        if form.is_valid():
            form.save()
            return redirect('liste_veto')
    return redirect('liste_veto')


