from django.db import models

from .shipment import Shipment
from .resupply_order_item import ResupplyOrderItem

class ShipmentItem(models.Model):
    shipment = models.ForeignKey(Shipment)
    order_item = models.ForeignKey(ResupplyOrderItem, null=True, on_delete=models.SET_NULL)
    received_quantity = models.IntegerField()
