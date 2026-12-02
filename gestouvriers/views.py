from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login
from .models import Activites, Membres, versets, Messages
from AuthentificationApp.models import Profil
from .form import CustomMembers, CustomActivities, CustomVersets,ChangePassword
import folium
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.contrib.auth.models import User


@login_required
def activite(request):
    activite_list=Activites.objects.all()
    return render(request, 'pages/voirplus.html',{'activites':activite_list})

@login_required
def membre(request):
    membre_list=Membres.objects.all()
    verset=versets.objects.all()
    map_obj = folium.Map(location=[-4.4419, 15.2663], zoom_start=10)
    folium.Marker([-4.4419, 15.2663], popup="Kinshasa").add_to(map_obj)
    map_html = map_obj._repr_html_()
    return render(request,'pages/communaute.html',{
        'membres':membre_list,
        'versets':verset,
        'map_html': map_html
    })

@login_required
def admin(request):
    activites=Activites.objects.all()
    membres=Membres.objects.all()
    verset_bibl=versets.objects.all()
    if not request.user.is_superuser:
        raise PermissionDenied
    

    return render(request,'admin/pages/admin.html',{
        'Activites':activites,
        'Membres':membres,
        'Versets':verset_bibl
    })
    

@login_required
def admin_aff_membres(request):
    if request.method == "POST":
        form = CustomMembers(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request,'Membre ajouté avec succès !')
    else:
        form=CustomMembers()
    activites=Activites.objects.all()
    membres=Membres.objects.all()
    verset_bibl=versets.objects.all()
    return render(request,'admin/pages/admin_membre.html',{
        'Activites':activites,
        'Membres':membres,
        'Versets':verset_bibl,
        'form':form
    })

    
@login_required
def admin_activites(request):
    if request.method=="POST":
        form=CustomActivities(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Activité enregistrée')
    else: 
        form=CustomActivities()
    activites=Activites.objects.all()
    membres=Membres.objects.all()
    verset_bibl=versets.objects.all()
    return render(request,'admin/pages/admin_activites.html',{
        'Activites':activites,
        'Membres':membres,
        'Versets':verset_bibl,
        'form':form
    })  
@login_required
def admin_versets(request):
    if request.method == "POST":
        form=CustomVersets(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'Verset ajouté avec succès !')
    else:
        form=CustomVersets()
        
    activites=Activites.objects.all()
    membres=Membres.objects.all()
    verset_bibl=versets.objects.all()
    return render(request,'admin/pages/admin_versets.html',{
        'Activites':activites,
        'Membres':membres,
        'Versets':verset_bibl,
        'form':form
    })   
     
@login_required
def accueil_view(request):
    activites=Activites.objects.all()
    return render(request, 'pages/index.html',{
        'activite':activites
    })
@login_required
def Communaute(request):
    mon_profil= Profil.objects.get(user=request.user)
    return render(request,'pages/Communaute.html', {'profil':mon_profil})


def Politiques(request):
    return render(request,'pages/politiques.html')

def aide(request):
    return render(request,'pages/aide.html')


def details_activites(request,id):
   
    activites= get_object_or_404(Activites,id=id)
    return render(request, 'pages/details_activites.html', {'activite':activites})

def chg_pw(request, pk):
    pw= get_object_or_404(User, pk=pk)
    form=ChangePassword()
    if request.method=='POST':
        form=ChangePassword(request.POST)
        if form.is_valid():
            form.save()

    
def error_404_view(request, exception):
    return render(request, 'pages/404.html', status=404)