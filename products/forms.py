from django import forms
from .models import Product, Category
from partners.models import Supplier


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'name',
            'category',
            'supplier',
            'quantity',
            'min_quantity',
            'wholesale_price',
            'retail_price',
            'barcode',
            'extra_info',
        ]

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'extra_info']