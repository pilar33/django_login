from django.db.models.signals import post_save # señal que se dispara luego de guardar un modelo
from django.dispatch import receiver # decorador para registrar la función como "receptor"
from django.contrib.auth.models import User # modelo de usuario por defecto de Django
from .models import Alumno # tu perfil extendido del usuario (OneToOne con User)

# /*
# signals.py concentra reacciones automáticas a eventos del ciclo de vida de los modelos. 
# En tu caso, escucha el evento post_save de User y garantiza que cada usuario tenga su perfil Alumno asociado (relación 1–a–1) sin tocar la tabla auth_user.
# Ventajas: centraliza la lógica (funciona igual si el usuario se crea desde el admin, un formulario propio o un import masivo) y mantiene desacoplado el MVT.
# */


@receiver(post_save, sender=User)
def crear_o_actualizar_alumno(sender, instance, created, **kwargs):
    """
    Este receptor se ejecuta SIEMPRE que se guarda un User.
    - Si el User fue creado recién (created=True), crea el perfil Alumno enlazado (1-1).
    - Si ya existía (created=False), asegura que el perfil exista y, si existe, lo vuelve a guardar.
    """
    if created:
        # Caso 1: se creó un User nuevo (p. ej., registro o alta en admin)
        # Creamos el Alumno para mantener la relación 1-1 sin modificar auth_user.
        Alumno.objects.create(user=instance, dni=None, legajo=None)
    else:
        # Caso 2: se actualizó un User existente (p. ej., cambio de nombre, mail, etc.)
        # Asegura que el perfil exista; si no existe por algún motivo, lo crea.
        # get_or_create devuelve (objeto, creado_bool)
        Alumno.objects.get_or_create(user=instance, defaults={'dni': None, 'legajo': None})
        # Si el User ya tenía perfil, lo guardamos por si tenés lógica en save()
        # del modelo Alumno (por ejemplo, actualizar campos derivados).
        if hasattr(instance, 'alumno'):
            instance.alumno.save()
