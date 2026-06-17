from django.shortcuts import render
from .models import PurchaseOrder


def purchase_list(request):
    orders = PurchaseOrder.objects.select_related('supplier').order_by('-id')

    return render(request, 'orders/purchase_list.html', {
        'orders': orders
    })