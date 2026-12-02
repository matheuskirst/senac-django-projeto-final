from django.db import models

class StockLevelStatus(models.IntegerChoices):
    IN_STOCK = 1, "Em Estoque"
    LOW_STOCK = 2, "Estoque Baixo"
    OUT_OF_STOCK = 3, "Fora de Estoque"
