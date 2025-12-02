from django.urls import path
from apps.users.api.views import UserApiView, user_api_view, user_detail_api_view

urlpatterns = [
    path('user/', UserApiView.as_view(), name='user'),
    path('user2/', user_api_view, name='user2'),# ruta de la funcion con decorador
    path('user_detail/<int:pk>/', user_detail_api_view, name='user_detail'),
]