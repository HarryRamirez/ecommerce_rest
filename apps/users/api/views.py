from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.decorators import api_view
from apps.users.models import User
from apps.users.api.serializers import TestUserSerializer, UserSerializer



# haciendo lo mismo pero usando decorador 
# aqui pasamos que tipo de metodos vamos a usar
@api_view(['GET', 'POST'])
def user_api_view(request):
    if request.method == 'GET':
        users = User.objects.all()
        # como se va ser una lasta de usuarios agregamos el many
        serializer = UserSerializer(users, many=True)
        # si no le ponemos estatus por defecto va ser 200
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        # deserializa
        serializer = UserSerializer(data = request.data)

        # valida lo que se recibe y tambien hace validacion segun las validaciones del modelo
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        # muestra error al fallar la validacion
        return Response(serializer.errors, status.HTTP_400_BAD_REQUEST)
    



@api_view(['GET', 'PUT', 'DELETE'])
def user_detail_api_view(request, pk=None):

    if request.method == 'GET':
        user = User.objects.filter(id=pk).first()
        serializer = UserSerializer(user)

        return Response(serializer.data)
    
    elif request.method == 'PUT':
        user = User.objects.filter(id=pk).first()
        serializer = UserSerializer(user, data = request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(serializer.errors)
    
    elif request.method == 'DELETE':
        user = User.objects.filter(id=pk).first()
        if user is None:
            return Response({'message': 'No existe ese usuario'}, status=status.HTTP_404_NOT_FOUND)
        user.delete()
        return Response({'message': 'Usuario eliminado correctamente'}, status=status.HTTP_200_OK)
        





class UserApiView(APIView):
    
    def get(self, request):
        users = User.objects.all()
        serializer = UserSerializer(users, many=True)

        return Response(serializer.data)
    










# Usando un serializdor sin vinculo a un metodo
@api_view(['GET', 'POST'])
def user_api_view(request):
    if request.method == 'GET':
        users = User.objects.all()
        serializer = UserSerializer(users, many=True)

        test_data = {
            "name": "kenny",
            "email": "kenny@gmail.com"
        }
        test_user = TestUserSerializer(data = test_data)
        if test_user.is_valid():
            print("Paso validacion")
        else:
            print(test_user.errors)# recicbimos o mostramos el json con los errores

        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        # deserializa
        serializer = UserSerializer(data = request.data)

        # valida lo que se recibe y tambien hace validacion segun las validaciones del modelo
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        # muestra error al fallar la validacion
        return Response(serializer.errors, status.HTTP_400_BAD_REQUEST)
    
