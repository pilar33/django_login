from django.urls import path
from django.contrib.auth import views as auth_views
from .forms import LoginForm
from .views import RegistroView, PerfilUpdateView
urlpatterns = [
    path('login/',  auth_views.LoginView.as_view(template_name='accounts/login.html',
                                                authentication_form=LoginForm), name='login'),
    # path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    # logout con redirección explícita
     path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('registro/', RegistroView.as_view(), name='registro'),
    path('perfil/', PerfilUpdateView.as_view(), name='perfil'),
]
