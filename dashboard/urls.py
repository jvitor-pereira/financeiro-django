from django.urls import path
from . import views   # IMPORT CORRETO

urlpatterns = [
    path('', views.login_view, name='login'),               # Tela de login
    path('home/', views.home, name='home'),                 # Dashboard
    path('logout/', views.logout_view, name='logout'),      # Logout
    path('editar/<int:id>/', views.editar_transacao, name='editar_transacao'),
    path('deletar/<int:id>/', views.deletar_transacao, name='deletar_transacao'),
]
