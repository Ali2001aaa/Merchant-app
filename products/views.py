from django.shortcuts import render, redirect, get_object_or_404

from .models import Product, Category
from .forms import ProductForm, CategoryForm


def product_list(request):
    products = Product.objects.select_related(
        'category', 'supplier'
    ).all()

    search = request.GET.get('search')
    if search:
        products = products.filter(name__icontains=search)

    return render(request, 'products/list.html', {
        'products': products
    })


def product_create(request):
    form = ProductForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('product_list')

    return render(request, 'products/form.html', {
        'form': form,
        'title': 'Yeni məhsul'
    })


def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)

    form = ProductForm(request.POST or None, instance=product)

    if form.is_valid():
        form.save()
        return redirect('product_list')

    return render(request, 'products/form.html', {
        'form': form,
        'title': 'Məhsulu dəyiş'
    })


def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        product.delete()
        return redirect('product_list')

    return render(request, 'products/delete.html', {
        'product': product
    })

def category_list(request):
    categories = Category.objects.all()

    search = request.GET.get('search')
    if search:
        categories = categories.filter(name__icontains=search)

    return render(request, 'categories/list.html', {
        'categories': categories
    })


def category_create(request):
    form = CategoryForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('category_list')

    return render(request, 'categories/form.html', {
        'form': form,
        'title': 'Yeni kateqoriya'
    })


def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)

    form = CategoryForm(request.POST or None, instance=category)

    if form.is_valid():
        form.save()
        return redirect('category_list')

    return render(request, 'categories/form.html', {
        'form': form,
        'title': 'Kateqoriyanı dəyiş'
    })


def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == 'POST':
        category.delete()
        return redirect('category_list')

    return render(request, 'categories/delete.html', {
        'category': category
    })