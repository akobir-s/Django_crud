from django.urls import path
from . import views


urlpatterns = [
    path('', views.products_list, name='product_list'),
    path('product-create/', views.create_product, name='product_create'),
    path('product-update/<int:pk>/', views.update_product, name='product_update'),
    path('product-delete/<int:pk>/', views.delete_product, name='product_delete'),
]
