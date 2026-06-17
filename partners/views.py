from django.shortcuts import render, redirect, get_object_or_404

from .models import Supplier
from .forms import SupplierForm


def supplier_list(request):
    suppliers = Supplier.objects.all()

    search = request.GET.get('search')
    if search:
        suppliers = suppliers.filter(name__icontains=search)

    return render(request, 'partners/suppliers/list.html', {
        'suppliers': suppliers
    })


def supplier_create(request):
    form = SupplierForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('supplier_list')

    return render(request, 'partners/suppliers/form.html', {
        'form': form,
        'title': 'Yeni təchizatçı'
    })


def supplier_update(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)

    form = SupplierForm(request.POST or None, instance=supplier)

    if form.is_valid():
        form.save()
        return redirect('supplier_list')

    return render(request, 'partners/suppliers/form.html', {
        'form': form,
        'title': 'Təchizatçını dəyiş'
    })


def supplier_delete(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)

    if request.method == 'POST':
        supplier.delete()
        return redirect('supplier_list')

    return render(request, 'partners/suppliers/delete.html', {
        'supplier': supplier
    })