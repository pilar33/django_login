from django.urls import path
from .views import HomeView, vista_privada
urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('privada/', vista_privada, name='vista_privada'),
]
