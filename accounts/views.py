from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, TemplateView
from django.shortcuts import render
from .forms import RegistroForm
from .models import Alumno

class RegistroView(CreateView):
    template_name = 'accounts/registro.html'
    form_class = RegistroForm
    success_url = reverse_lazy('home')
    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)  # auto-login
        return response

class HomeView(LoginRequiredMixin, TemplateView):
    template_name = 'accounts/home.html'

class PerfilUpdateView(LoginRequiredMixin, UpdateView):
    model = Alumno
    fields = ['dni', 'legajo', 'telefono', 'fecha_nacimiento']
    template_name = 'accounts/perfil_form.html'
    success_url = reverse_lazy('home')
    def get_object(self, queryset=None):
        return self.request.user.alumno
        
@login_required
def vista_privada(request):
    return render(request, 'accounts/vista_privada.html', {})
