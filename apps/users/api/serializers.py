from rest_framework import serializers
from apps.users.models import User



class UserTokenSerializer(serializers.ModelSerializer):
    class Meta:
        model = User,
        fields = ('username', 'email', 'name', 'last_name')

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'

    # hacemos que la conraseña se encripte al crear el usuario
    def create(self, validated_data):
        user = User(**validated_data)
        user.set_password(validated_data['password'])
        user.save()
        return user

    # aqui se encripta la contraseña al actulizar el usuario, se manda el super
    # segun los campos reqeuridos para no expecificarlos aqui, el limite es la catidad total
    def update(self, instance, validated_data):
        update_user = super().update(instance, validated_data)
        update_user.set_password(validated_data['password'])
        update_user.save()
        return update_user







class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = User

    # esto representa la infromacion que se va mostrar, se pasa asi en corchetes
    # por que hace referencia a que es un diccionario, de una lista de objetos
    # tambien se puede modificar la clave o la key segun como quiero que diga
    def to_representation(self, instance):
        return {
            'id': instance['id'],
            'username': instance['username'],
            'email': instance['email'],
            'password': instance['password']
        }






# serializador que no depende de un modelo
class TestUserSerializer(serializers.Serializer):
    name = serializers.CharField(max_length = 200)
    email = serializers.EmailField()

    # estoy validando si mi nombre esta en valor que o json que recibe
    #  y con raise, es como un return pero para errores, devolvemos un json con el mensaje
    def validate_name(self, value):
        if "kenny" in value:
            raise serializers.ValidationError("No puede ir ese nombre")
        return value

    def validate_email(self, value):
        if value == '':
            raise serializers.ValidationError("No puede estar vacio el campo email")
        return value

    # aqui se puede validar todos los campos
    def validate(self, data):
        if data['name'] in data['email']:
            raise serializers.ValidationError("El nombre no puede estar en el correo")
        return data