from django.db import models

class Curriculum(models.Model):
    nombre_completo = models.CharField(max_length=150)
    puesto = models.CharField(max_length=100)
    email = models.EmailField()
    telefono = models.CharField(max_length=20)
    
    linkedin = models.URLField(max_length=200 , blank=True , null=True)
    github = models.URLField(max_length=200 , blank=True , null=True)
    localidad = models.CharField(max_length=100 , blank=True)

    resumen = models.TextField()

    experiencia = models.TextField()
    educacion = models.TextField()

    idiomas = models.CharField(max_length=100 , blank=True)

    def __str__(self):
        return self.nombre_completo