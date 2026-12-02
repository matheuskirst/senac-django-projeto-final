from django.db import models

class MovementType(models.IntegerChoices):
    RECEIVED_FROM_SUPPLIER = 1, "Recebido de fornecedor"
    SHIPPED_TO_COSTUMER = 2, "Enviado para cliente"
    REMOVED_ADJUSTMENT = 3, "Ajuste (saída)"
    ADDED_ADJUSTMENT = 4, "Ajuste (entrada)"
