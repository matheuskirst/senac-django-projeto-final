from django.db import models

from .supplier import Supplier
from ..enums import ResupplyOrderStatus

class ResupplyOrder(models.Model):
    supplier = models.ForeignKey(Supplier, null=True, on_delete=models.SET_NULL)
    status = models.IntegerField(choices=ResupplyOrderStatus.choices)

    order_date = models.DateTimeField(auto_now_add=True)
