from django.db import models
from partners.models import Supplier
from products.models import Product

class PurchaseOrder(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
    )

    supplier = models.ForeignKey(Supplier, on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)
    planned_date = models.DateField()

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def calculate_total(self):
        total = sum(item.total for item in self.items.all())
        self.total_amount = total
        self.save(update_fields=['total_amount'])

    def confirm(self):
        if self.status == 'confirmed':
            return

        for item in self.items.all():
            product = item.product
            product.quantity += item.quantity
            product.save()

        self.status = 'confirmed'
        self.save()


class PurchaseOrderItem(models.Model):
    order = models.ForeignKey(
        PurchaseOrder,
        related_name='items',
        on_delete=models.CASCADE
    )
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    @property
    def total(self):
        return self.quantity * self.price
    

