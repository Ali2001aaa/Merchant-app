from django.urls import path

from .views import (
    product_list,
    product_create,
    product_update,
    product_delete,

    category_list,
    category_create,
    category_update,
    category_delete,
)

urlpatterns = [

    # PRODUCTS
    path('', product_list, name='product_list'),
    path('create/', product_create, name='product_create'),
    path('update/<int:pk>/', product_update, name='product_update'),
    path('delete/<int:pk>/', product_delete, name='product_delete'),

    # CATEGORIES
    path('categories/', category_list, name='category_list'),
    path('categories/create/', category_create, name='category_create'),
    path('categories/update/<int:pk>/', category_update, name='category_update'),
    path('categories/delete/<int:pk>/', category_delete, name='category_delete'),
]