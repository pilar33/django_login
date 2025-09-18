from django.db import models
from django.contrib.auth.models import User
class Alumno(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='alumno')
    dni = models.CharField('DNI', max_length=20, unique=True, blank=True, null=True)
    legajo = models.CharField('Legajo', max_length=20, unique=True, blank=True, null=True)
    telefono = models.CharField('Teléfono', max_length=30, blank=True)
    fecha_nacimiento = models.DateField('Fecha de nacimiento', blank=True, null=True)
    class Meta:
        verbose_name = 'Alumno'
        verbose_name_plural = 'Alumnos'
    def __str__(self):
        nombre = self.user.get_full_name() or self.user.username
        return f"{nombre} ({self.legajo or 's/legajo'})"
