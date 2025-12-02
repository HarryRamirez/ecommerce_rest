from django.contrib.sessions.models import Session
from datetime import datetime
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authtoken.models import  Token
from rest_framework.authtoken.views import ObtainAuthToken
from apps.users.api.serializers import UserTokenSerializer

class UserToken(APIView):
    def get(self, request, *args, **kwargs):
        username = request.GET.get('username')
        try:
            user_token = Token.objects.get(user=UserTokenSerializer.Meta.model.objects.filter(username=username)).first()
            return Response({'token': user_token.key})
        except:
            return Response({'error': 'credenciales enviadas incorrectas'}, status=status.HTTP_400_BAD_REQUEST)
class Login(ObtainAuthToken):

    def post(self, request, *args, **kwargs):
        login_serializer = self.serializer_class(data = request.data, context = {'request':request})
        if login_serializer.is_valid():
            user = login_serializer.validated_data['user']# obtenemos el usuario
            if user.is_active:
                token,created = Token.objects.get_or_create(user=user)
                user_serializer = UserTokenSerializer(user)
                if created:
                    return Response({
                        'token': token.key,
                        'user': user_serializer.data,
                        'message': 'incicio de sesion exitosa'
                        }
                        ,status=status.HTTP_200_OK)
                else:# si vuelve a dar iniciar sesion destruye el token y crea uno nuevo
                    # filtramos por que sea mayor o igual a la hora actual
                    all_sessions = Session.objects.filter(expire_date__gte=datetime.now())
                    if all_sessions.exists():
                        for session in all_sessions:
                            session_data = session.get_decoded()
                            if user.id == int(session_data.get('_auth_user_id')):
                                session.delete()
                    token.delete()
                    token = Token.objects.create(user=user)
                    return Response({
                        'token': token.key,
                        'user': user_serializer.data,
                        'message': 'incicio de sesion exitosa'
                        }
                        ,status=status.HTTP_200_OK)
            else:
                return Response({'message': 'este uauario no puede iniciar sesion'}, status=status.HTTP_401_UNAUTHORIZED)
        else:
            return Response({'message': 'uasuario o contraseña incorrecta'}, status=status.HTTP_400_BAD_REQUEST)
        
        return Response({'message': 'Hola esde response'}, status=status.HTTP_200_OK)
    


class Logout(APIView):
    # se debe hacer con post
    def get(self, request, *args, **kwargs):
        try:
            token = request.GET.get('token')
            token = Token.objects.filter(key=token).first()

            if token:
                user = token.user
                all_sessions = Session.objects.filter(expire_date__gte=datetime.now())
                if all_sessions.exists():
                    for session in all_sessions:
                        session_data = session.get_decoded()
                        if user.id == int(session_data.get('_auth_user_id')):
                            session.delete()
                token.delete()

                session_message = 'Sesiones de usuarios eliminados'
                token_message = 'Token eliminado'

                return Response({'seesion_message': session_message, 'token_message': token_message}, status=status.HTTP_200_OK)
            return Response({'error': 'No se ha encontrado un usuario con estas credenciales'}, status=status.HTTP_400_BAD_REQUEST)
        
        except:
            return Response({'error': 'No se ha encontrado token en la peticion'}, status=status.HTTP_409_CONFLICT)