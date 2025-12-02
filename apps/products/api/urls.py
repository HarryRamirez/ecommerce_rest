from django.urls import path
from apps.products.api.views.general_views import MeasureUnitListAPIView, CategoryProductListAPIView, IndicatorListAPIView
from apps.products.api.views.product_views import ProductListAPIView, ProductCreateAPIView, ProductRetrieveAPIView, ProductDestroyAPIView, ProductUpdateAPIView

urlpatterns = [
    path('measure/', MeasureUnitListAPIView.as_view(), name='measure'),
    path('category-product/', CategoryProductListAPIView.as_view(), name='category'),
    path('indicator/', IndicatorListAPIView.as_view(), name='indicator'),
    path('product/', ProductListAPIView.as_view(), name='product'),
    path('create_product/', ProductCreateAPIView.as_view(), name='create_product'),
    path('detail_product/<int:pk>/', ProductRetrieveAPIView.as_view(), name='detail_product'),
    path('destroy_product/<int:pk>/', ProductDestroyAPIView.as_view(), name='destroy_product'),
    path('update_product/<int:pk>/', ProductUpdateAPIView.as_view(), name='update_product'),

]