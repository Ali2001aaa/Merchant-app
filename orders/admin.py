from django.contrib import admin
from .models import PurchaseOrder, PurchaseOrderItem


class PurchaseOrderItemInline(admin.TabularInline):
    model = PurchaseOrderItem
    extra = 1


@admin.register(PurchaseOrder)
class PurchaseOrderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'supplier',
        'status',
        'total_amount',
        'created_at'
    )

    inlines = [PurchaseOrderItemInline]

    actions = ['confirm_orders']

    def confirm_orders(self, request, queryset):
        for order in queryset:
            order.confirm()