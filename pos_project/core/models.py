import uuid
from django.db import models
from pos_project.choices import EstadoEntidades

class GrupoArticulo(models.Model):
    grupo_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    codigo_grupo = models.CharField(max_length=5, null=False, unique=True)
    nombre_grupo = models.CharField(max_length=100, null=False)
    estado = models.IntegerField(
        choices=EstadoEntidades.choices, 
        default=EstadoEntidades.ACTIVO
    )
    
    class Meta:
        db_table = 'grupos_articulos'
        verbose_name = 'Grupo de Artículo'
        verbose_name_plural = 'Grupos de Artículos'
        ordering = ['codigo_grupo']
    
    def __str__(self):
        return f"{self.codigo_grupo}"

class LineaArticulo(models.Model):
    linea_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    codigo_linea = models.CharField(max_length=5, null=False, unique=True)
    nombre_linea = models.CharField(max_length=100, null=False)
    grupo = models.ForeignKey(
        GrupoArticulo, 
        on_delete=models.PROTECT,
        related_name='lineas'
    )
    estado = models.IntegerField(
        choices=EstadoEntidades.choices, 
        default=EstadoEntidades.ACTIVO
    )
    
    class Meta:
        db_table = 'lineas_articulos'
        verbose_name = 'Línea de Artículo'
        verbose_name_plural = 'Líneas de Artículos'
        ordering = ['codigo_linea']
    
    def __str__(self):
        return f"{self.codigo_linea} - {self.nombre_linea}"