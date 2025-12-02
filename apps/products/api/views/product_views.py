from apps.base.api import GeneralListAPIView
from rest_framework import generics, viewsets
from rest_framework.response import Response
from rest_framework import status
from apps.products.api.serializers.product_serializers import ProductSerializer, ProductCreateSerializer
from apps.products.models import Product


class ProductListAPIView(GeneralListAPIView):
    serializer_class = ProductSerializer



class ProductCreateAPIView(generics.CreateAPIView):
    serializer_class = ProductCreateSerializer

    def post(self, request):
        serializer = self.serializer_class(data = request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'producto creado'}, status=status.HTTP_201_CREATED)
    
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductRetrieveAPIView(generics.RetrieveAPIView):
    serializer_class = ProductCreateSerializer
    #queryset = Product.objects.filter(state=True) de esta forma no es necesario crear el get_queryset

    def get_queryset(self):

        #return Product.objects.filter(state=True) es mejor usar asi

        # aqui usamos el serializador que se paso en serializer_class y obtenemos el modelo que se pasa
        # y hacemos un filtrado por estado activo
        return self.get_serializer().Meta.model.objects.filter(state=True)


class ProductDestroyAPIView(generics.DestroyAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        return self.get_serializer().Meta.model.objects.filter(state=True)
    
    """"hacemos un eliminacion logica por el estado"""
    def delete(self, request, pk=None):
        product = self.get_queryset().filter(id=pk).first()

        if product:
            product.state = False
            product.save()
            return Response({'message': 'prodcuto eliminado'}, status=status.HTTP_200_OK)
        
        return Response({'message': 'No se pud eliminar el producto'}, status=status.HTTP_400_BAD_REQUEST)
    

class ProductUpdateAPIView(generics.UpdateAPIView):
    serializer_class = ProductCreateSerializer

    def get_queryset(self, pk):
        return self.get_serializer().Meta.model.objects.filter(state=True).filter(id=pk).first() 

    def patch(self, request, pk=None):

        if self.get_queryset(pk):
            product_serializer = self.serializer_class(self.get_queryset(pk))
            return Response(product_serializer.data, status=status.HTTP_200_OK)
        return Response({'message': 'No existe ese producto'}, status=status.HTTP_400_BAD_REQUEST)
    
    def put(self, request, pk=None):
        if self.get_queryset(pk):
            product_serializer = self.serializer_class(self.get_queryset(pk), data=request.data)
            if product_serializer.is_valid():
                product_serializer.save()
                return Response(product_serializer.data, status=status.HTTP_200_OK)
        return Response(product_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    





# Uso de los viewSets --------------------

class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer
    queryset = Product.objects.filter(state=True)