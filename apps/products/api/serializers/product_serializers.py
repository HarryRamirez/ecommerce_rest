from rest_framework import serializers
from apps.products.models import Product
from apps.products.api.serializers.general_serializers import CategoryProductSerializer, MeasureUnitSerializer



class ProductCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        exclude = ('state', 'create_date', 'modified_date', 'deleted_date')


        

# metodo 1 de como relacionar serializadores de modelos relacionados
class ProductSerializer(serializers.ModelSerializer):
    # llamamos los serializadores que tiene los datos ya que se van a ver o a usar
    # como sons serializadores de otro archivo entonces los importamos
    # el nombre que le damos debe ser el mismo al que tenemos en nuestro modelo
    measure_unit = MeasureUnitSerializer()
    category_product = CategoryProductSerializer()
    class Meta:
        model = Product
        exclude = ('state', 'create_date', 'modified_date', 'deleted_date')




# metodo 2 de como relacionar serializadores de modelos relacionados
class ProductSerializer2(serializers.ModelSerializer):
    # aca hacemos referencia al __str__ del modelo es decir que lo que tenga
    # el str del modelo eso es lo que nos va a mostrar
    # el nombre que le damos debe ser el mismo al que tenemos en nuestro modelo
    measure_unit = serializers.StringRelatedField()
    category_product = serializers.StringRelatedField()
    class Meta:
        model = Product
        exclude = ('state', 'create_date', 'modified_date', 'deleted_date')



# metodo 3 de como relacionar serializadores de modelos relacionados
class ProductSerializer3(serializers.ModelSerializer):

    class Meta:
        model = Product
        exclude = ('state', 'create_date', 'modified_date', 'deleted_date')
        
    # usamos esta funcion y creamos el JSON a mostrar
    def to_representation(self, instance):
        return {
            'id': instance.id,
            'description': instance.description,
            'image': instance.image if instance.image != '' else '',# validamos si viene vacio me muestre cadena vacia
            'measure_unit': instance.measure_unit.description,
            'category_product': instance.category_product.description

        }