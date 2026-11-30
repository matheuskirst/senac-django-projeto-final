from django.db import models

from .product import Product
from .resupply_order import ResupplyOrder

class ResupplyOrderItem(models.Model):
    order = models.ForeignKey(ResupplyOrder, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, null=True, on_delete=models.SET_NULL)
    quantity = models.IntegerField()
    unit_price = models.FloatField()
