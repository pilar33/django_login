from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

class LoginForm(AuthenticationForm):
    """
    Formulario de autenticación basado en el nativo de Django.
    - NO cambia la lógica de validación (usuario/contraseña), solo la presentación (labels/placeholders).
    - Importante: AuthenticationForm espera que le pases 'request' al instanciarlo si lo usás a mano.
      Si usás LoginView (vistas genéricas), Django se encarga de eso.
    """
    username = forms.CharField(
        label='Usuario',
        widget=forms.TextInput(attrs={'placeholder': 'usuario'})
    )
    password = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput(attrs={'placeholder': '••••••••'})
    )

class RegistroForm(UserCreationForm):
    """
    Formulario de registro que extiende el UserCreationForm nativo.
    - Trae validaciones de contraseña (p1/p2 coinciden + AUTH_PASSWORD_VALIDATORS si están en settings).
    - 'username' ya valida unicidad.
    - Agregamos 'email' obligatorio y lo validamos único en clean_email().
    """
    email = forms.EmailField(required=True, label='Email')

    class Meta:
        # Indicamos que el modelo base es el User nativo
        model = User
        # Orden y selección de campos a mostrar (password1/2 los provee UserCreationForm)
        fields = ["username", "first_name", "last_name", "email", "password1", "password2"]

    def clean_email(self):
        """
        Valida que el email no esté ya registrado.
        - Normalizamos a minúsculas para evitar duplicados por casing (FoO@bar == foo@bar).
        """
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Este email ya está registrado.")
        return email

    def save(self, commit=True):
        """
        Guarda el usuario con el email normalizado.
        - Usamos commit=False para setear el email antes del .save().
        - Si commit=True (lo normal) se persiste en DB.
        - Si tenés señales (post_save) para crear el perfil Alumno, se van a disparar acá.
        """
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"].lower()
        if commit:
            user.save()
        return user

