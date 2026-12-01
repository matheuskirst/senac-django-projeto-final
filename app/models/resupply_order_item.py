from django.db import models

from .product import Product
from .resupply_order import ResupplyOrder

class ResupplyOrderItem(models.Model):
    order = models.ForeignKey(ResupplyOrder, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, null=True, on_delete=models.SET_NULL)

    quantity_ordered = models.PositiveIntegerField()
    quantity_received = models.PositiveIntegerField(default=0)

    @property
    def is_received(self):
        return self.quantity_received >= self.quantity_ordered
    
    @property
    def is_partially_received(self):
        return 0 < self.quantity_received < self.quantity_ordered
    
    @property
    def quantity_remaining(self):
        return self.quantity_ordered - self.quantity_received
