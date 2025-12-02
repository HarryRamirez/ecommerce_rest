#from rest_framework import generics
#from apps.products.models import MeasureUnit, CategoryProduct, Indicator
from apps.base.api import GeneralListAPIView # usamos el view generico
from apps.products.api.serializers.general_serializers import MeasureUnitSerializer, CategoryProductSerializer, IndicatorSerializer 


# Listar las unidades de medida
class MeasureUnitListAPIView(GeneralListAPIView):
    serializer_class = MeasureUnitSerializer

    #def get_queryset(self):
    #    return MeasureUnit.objects.filter(state=True)
    

# Listar las categorias de producto
class CategoryProductListAPIView(GeneralListAPIView):
    serializer_class = CategoryProductSerializer

    #def get_queryset(self):
    #    return CategoryProduct.objects.filter(state=True)
    

# Listar los indicadores
class IndicatorListAPIView(GeneralListAPIView):
    serializer_class = IndicatorSerializer

    #def get_queryset(self):
    #    return Indicator.objects.filter(state=True)