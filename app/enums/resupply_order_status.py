from django.db import models

class ResupplyOrderStatus(models.IntegerChoices):
    PENDING = 1, "Pendente"
    COMPLETED = 2, "Completo"
