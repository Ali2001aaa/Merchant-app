from django.contrib import admin

from .models import (
    Category,
    Product,
)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
    )

    search_fields = (
        'name',
    )


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'category',
        'supplier',
        'quantity',
        'min_quantity',
        'retail_price',
    )

    list_filter = (
        'category',
        'supplier',
    )

    search_fields = (
        'name',
        'barcode',
    )