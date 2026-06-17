from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('products/', include('products.urls')),
    path('orders/', include('orders.urls')),
    path('', include('core.urls')),
    path('', include('products.urls')),
    path('', include('partners.urls')),
]