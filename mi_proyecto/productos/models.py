from django.db import models

# Create your models here.
class Productos(models.Model):
    nombre = models.CharField(max_length=100, default="")
    descripcion = models.TextField(max_length=1000, default="")
    precio = models.IntegerField(default=0)
    stock = models.IntegerField(default=0)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre