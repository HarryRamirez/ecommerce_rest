from django.contrib import admin
from apps.products.models import *
# Register your models here.

# esto es para organizar que quremos ver dentro de Measure, es decir que informacion
class MeasureUnitAdmin(admin.ModelAdmin):
    list_display = ('id', 'description')

class CategoryProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'description')


admin.site.register(MeasureUnit, MeasureUnitAdmin)
admin.site.register(CategoryProduct, CategoryProductAdmin)
admin.site.register(Indicator)
admin.site.register(Product)