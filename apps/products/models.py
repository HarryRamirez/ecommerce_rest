from django.db import models
from simple_history.models import HistoricalRecords
from apps.base.models import BaseModel
# Create your models here.


# modelo para la unidad de medidas
class MeasureUnit(BaseModel):
    description = models.CharField('Descripcion', max_length=50, blank=False, null=False, unique=True)
    historical = HistoricalRecords()# para llevar el historial

    # para poder llevar el registro del usuario quien modifica en el historial
    @property
    def _history_user(self):
        return self.changed_by
    
    @_history_user.setter
    def _history_user(self, value):
        self.changed_by = value

    class Meta:
        verbose_name = 'Unidad de Medida'
        verbose_name_plural = 'Unidades de Medida'
    
    def __str__(self):
        return self.description
    


# Modelo de descripcion del producto
class CategoryProduct(BaseModel):
    description = models.CharField('Descripcion', max_length=50, blank=False, null=False, unique=True)
    historical = HistoricalRecords()# para llevar el historial

    # para poder llevar el registro del usuario quien modifica en el historial
    @property
    def _history_user(self):
        return self.changed_by
    
    @_history_user.setter
    def _history_user(self, value):
        self.changed_by = value

    class Meta:
        verbose_name = 'Categoria de Producto'
        verbose_name_plural = 'Categorias de Productos'
    
    def __str__(self):
        return self.description



# Modelo de indicador de oferta o descuento
class Indicator(BaseModel):
    descount_value = models.PositiveSmallIntegerField(default=0)
    category_product = models.ForeignKey(CategoryProduct, on_delete=models.CASCADE, verbose_name='Indicador de Oferta')
    historical = HistoricalRecords()# para llevar el historial

    # para poder llevar el registro del usuario quien modifica en el historial
    @property
    def _history_user(self):
        return self.changed_by
    
    @_history_user.setter
    def _history_user(self, value):
        self.changed_by = value

    class Meta:
        verbose_name = 'Indicador de Oferta'
        verbose_name_plural = 'Indicadores de Ofertas'
    
    def __str__(self):
        return f'Oferta de la categoria {self.category_product} : {self.descount_value}%'




# modelo del producto
class Product(BaseModel):
    name = models.CharField('Nombre del producto', max_length=150, blank=False, null=False, unique=True)
    description = models.TextField('Descripcion del producto', blank=False, null=False)
    image = models.ImageField('Imagen del producto', upload_to='products/', blank=True, null=True)
    measure_unit = models.ForeignKey(MeasureUnit, on_delete=models.CASCADE, verbose_name='Unidad de Medida', null=True)
    category_product = models.ForeignKey(CategoryProduct, on_delete=models.CASCADE, verbose_name='Categoria de Producto', null=True)
    historical = HistoricalRecords()# para llevar el historial

    # para poder llevar el registro del usuario quien modifica en el historial
    @property
    def _history_user(self):
        return self.changed_by
    
    @_history_user.setter
    def _history_user(self, value):
        self.changed_by = value

    class Meta:
        verbose_name = 'Nombre de Producto'
        verbose_name_plural = 'Nombres de Productos'
    
    def __str__(self):
        return self.name
