from django.urls import path

from . import views
urlpatterns = [
    path('activites/', views.activite, name='voirplus'),
    path('Communaute/', views.membre, name='Communaute'),
    path('Administrateur/', views.admin, name='Admin'),
    path('Membres(enregistres)/',views.admin_aff_membres, name="admin_membres"),
    path('Activites/',views.admin_activites, name="admin_activites"),
    path('Versets/',views.admin_versets, name="admin_versets"),
    path('', views.accueil_view, name='Accueil'),
    path('Politiques/',views.Politiques, name='Politiques' ),
    path('Aide/', views.aide, name='Aide'),
    path('Detail<int:id>/', views.details_activites, name="details")
]
