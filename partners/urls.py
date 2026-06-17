from django.urls import path
from .views import (
    supplier_list,
    supplier_create,
    supplier_update,
    supplier_delete,
)

urlpatterns = [
    path('suppliers/', supplier_list, name='supplier_list'),
    path('suppliers/create/', supplier_create, name='supplier_create'),
    path('suppliers/update/<int:pk>/', supplier_update, name='supplier_update'),
    path('suppliers/delete/<int:pk>/', supplier_delete, name='supplier_delete'),
]