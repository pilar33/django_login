# Vistas genéricas y utilidades que usamos:
from django.contrib.auth import login                               # para iniciar sesión programáticamente
from django.contrib.auth.decorators import login_required            # decorador para FBV que exige login
from django.contrib.auth.mixins import LoginRequiredMixin            # mixin para CBV que exige login
from django.urls import reverse_lazy                                 # resuelve URLs "perezosamente" (en tiempo de ejecución)
from django.views.generic import CreateView, TemplateView, UpdateView
from django.shortcuts import render

# Tu modelo de perfil 1–1 con User:
from .models import Alumno
# Tu formulario de registro que extiende UserCreationForm:
from .forms import RegistroForm


class RegistroView(CreateView):
    """
    Vista basada en clases (CBV) para registrar un nuevo usuario.
    - Muestra un formulario (GET) y lo procesa (POST) usando CreateView.
    - Si el formulario es válido, crea el usuario y (abajo) hace login automático.
    """
    template_name = 'accounts/registro.html'   # plantilla del formulario de registro
    form_class = RegistroForm                  # form que valida username/email/contraseñas
    success_url = reverse_lazy('home')         # a dónde redirigir cuando todo sale bien
    # Nota: reverse_lazy difiere de reverse porque resuelve la URL cuando la vista se usa,
    # evitando problemas de importación al levantar Django.

    def form_valid(self, form):
        """
        Este método se ejecuta solo si form.is_valid() == True.
        1) Llama al CreateView original para guardar el objeto (User) -> self.object
        2) Inicia sesión automáticamente con ese usuario
        3) Devuelve la respuesta (redirige a success_url)
        """
        response = super().form_valid(form)    # guarda el User y deja el obj en self.object
        login(self.request, self.object)       # auto-login del usuario recién creado
        return response


class HomeView(LoginRequiredMixin, TemplateView):
    """
    Home protegido: solo accede quien está autenticado.
    - LoginRequiredMixin redirige a settings.LOGIN_URL si no hay sesión.
    - Renderiza una plantilla estática/simple.
    """
    template_name = 'accounts/home.html'


class PerfilUpdateView(LoginRequiredMixin, UpdateView):
    """
    Edición del perfil 'Alumno' del usuario autenticado.
    - UpdateView muestra el form con los campos indicados y guarda cambios en POST.
    - LoginRequiredMixin exige sesión.
    """
    model = Alumno
    fields = ['dni', 'legajo', 'telefono', 'fecha_nacimiento']  # campos editables del perfil
    template_name = 'accounts/perfil_form.html'
    success_url = reverse_lazy('home')  # luego de guardar, vuelve a Home

    def get_object(self, queryset=None):
        """
        Devuelve el objeto 'Alumno' a editar.
        - Usamos la relación 1–1: request.user.alumno
        - Requiere que el perfil exista (por signal post_save o creación manual).
        """
        return self.request.user.alumno
        # Alternativa más defensiva si temés que falte el perfil:
        # from django.shortcuts import get_object_or_404
        # return get_object_or_404(Alumno, user=self.request.user)


@login_required
def vista_privada(request):
    """
    Ejemplo de Function-Based View (FBV) protegida con decorador.
    - Si no hay sesión, redirige a LOGIN_URL.
    - Si hay sesión, renderiza la plantilla.
    """
    return render(request, 'accounts/vista_privada.html', {})
