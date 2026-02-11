from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('reformas/', views.reformas, name='reformas'),
    path('cesta/', views.cesta, name='cesta'),
    path('contato/', views.contato, name='contato'),
]
