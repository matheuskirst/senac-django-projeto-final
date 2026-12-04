from django.core.management import BaseCommand
from django.db import transaction

from ...enums import StockLevelStatus
from ...models import Product,  Brand, Category

class Command(BaseCommand):
    help = "Populate the database with products"

    def handle(self, *args, **options):

        with transaction.atomic():
            categories_codes = (
                ("Processadores", "CPU"),
                ("Placas de Vídeo", "GPU"),
                ("Memórias", "RAM"),
                ("Discos Rígidos", "HDD"),
                ("Discos Sólidos", "SSD"),
                ("Fontes", "PSU"),
                ("Outros", "OUT"),
            )

            categories = {
                name: Category.objects.get_or_create(name=name, code=code)[0]
                for name, code in categories_codes
            }

            brands_codes = (
                ("Intel", "INT"),
                ("Nvidia", "NVD"),
                ("AMD", "AMD"),
                ("Samsung", "SAM"),
                ("Outros", "OUT"),
            )

            brands = {
                name: Brand.objects.get_or_create(name=name, code=code)[0]
                for name, code in brands_codes
            }
        
            products = [
                # Processadores
                {
                    "name": "Intel Core i5-12400F",
                    "sku": "INT-CPU-001",
                    "description": "Processador Intel Core i5 de 12ª geração, 6 núcleos.",
                    "brand": "Intel",
                    "category": "Processadores",
                    "stock_quantity": 15,
                    "reorder_point": 10,
                },
                {
                    "name": "Intel Core i7-13700K",
                    "sku": "INT-CPU-002",
                    "description": "Processador Intel Core i7 de 13ª geração.",
                    "brand": "Intel",
                    "category": "Processadores",
                    "stock_quantity": 4,
                    "reorder_point": 8,
                },
                {
                    "name": "AMD Ryzen 5 5600",
                    "sku": "AMD-CPU-001",
                    "description": "Processador AMD Ryzen 5 com 6 núcleos e 12 threads.",
                    "brand": "AMD",
                    "category": "Processadores",
                    "stock_quantity": 0,
                    "reorder_point": 10,
                },
                {
                    "name": "AMD Ryzen 7 7800X3D",
                    "sku": "AMD-CPU-002",
                    "description": "Processador AMD Ryzen 7 com tecnologia 3D V-Cache.",
                    "brand": "AMD",
                    "category": "Processadores",
                    "stock_quantity": 12,
                    "reorder_point": 5,
                },

                # Placas de Vídeo
                {
                    "name": "NVIDIA GeForce RTX 3060 12GB",
                    "sku": "NVD-GPU-001",
                    "description": "Placa de vídeo NVIDIA GeForce RTX 3060 com 12GB GDDR6.",
                    "brand": "Nvidia",
                    "category": "Placas de Vídeo",
                    "stock_quantity": 3,
                    "reorder_point": 8,
                },
                {
                    "name": "NVIDIA GeForce RTX 4070 SUPER",
                    "sku": "NVD-GPU-002",
                    "description": "Placa de vídeo NVIDIA RTX 4070 SUPER com 12GB GDDR6X.",
                    "brand": "Nvidia",
                    "category": "Placas de Vídeo",
                    "stock_quantity": 7,
                    "reorder_point": 5,
                },
                {
                    "name": "AMD Radeon RX 7600",
                    "sku": "AMD-GPU-001",
                    "description": "Placa de vídeo AMD Radeon RX 7600 com 8GB GDDR6.",
                    "brand": "AMD",
                    "category": "Placas de Vídeo",
                    "stock_quantity": 0,
                    "reorder_point": 5,
                },

                # Memórias
                {
                    "name": "Samsung DDR4 8GB 3200MHz",
                    "sku": "SAM-RAM-001",
                    "description": "Memória RAM DDR4 de 8GB com frequência de 3200MHz.",
                    "brand": "Samsung",
                    "category": "Memórias",
                    "stock_quantity": 25,
                    "reorder_point": 15,
                },
                {
                    "name": "Samsung DDR4 16GB 3200MHz",
                    "sku": "SAM-RAM-002",
                    "description": "Memória RAM DDR4 de 16GB com frequência de 3200MHz.",
                    "brand": "Samsung",
                    "category": "Memórias",
                    "stock_quantity": 6,
                    "reorder_point": 10,
                },
                {
                    "name": "Samsung DDR5 32GB 5600MHz",
                    "sku": "SAM-RAM-003",
                    "description": "Memória RAM DDR5 de 32GB com frequência de 5600MHz.",
                    "brand": "Samsung",
                    "category": "Memórias",
                    "stock_quantity": 0,
                    "reorder_point": 8,
                },

                # Discos Rígidos
                {
                    "name": "Seagate Barracuda 1TB",
                    "sku": "OUT-HDD-001",
                    "description": "HD interno SATA de 1TB para desktops.",
                    "brand": "Outros",
                    "category": "Discos Rígidos",
                    "stock_quantity": 18,
                    "reorder_point": 10,
                },
                {
                    "name": "Seagate Barracuda 2TB",
                    "sku": "OUT-HDD-002",
                    "description": "HD interno SATA de 2TB para desktops.",
                    "brand": "Outros",
                    "category": "Discos Rígidos",
                    "stock_quantity": 4,
                    "reorder_point": 8,
                },

                # Discos Sólidos
                {
                    "name": "Samsung 970 EVO Plus 500GB",
                    "sku": "SAM-SSD-001",
                    "description": "SSD NVMe M.2 de 500GB com interface PCIe 3.0.",
                    "brand": "Samsung",
                    "category": "Discos Sólidos",
                    "stock_quantity": 12,
                    "reorder_point": 8,
                },
                {
                    "name": "Samsung 990 PRO 1TB",
                    "sku": "SAM-SSD-002",
                    "description": "SSD NVMe M.2 de 1TB com interface PCIe 4.0.",
                    "brand": "Samsung",
                    "category": "Discos Sólidos",
                    "stock_quantity": 2,
                    "reorder_point": 8,
                },

                # Fontes
                {
                    "name": "Corsair CV550 550W",
                    "sku": "OUT-PSU-001",
                    "description": "Fonte de alimentação de 550W com certificação 80 Plus Bronze.",
                    "brand": "Outros",
                    "category": "Fontes",
                    "stock_quantity": 9,
                    "reorder_point": 5,
                },
                {
                    "name": "Corsair RM750e 750W",
                    "sku": "OUT-PSU-002",
                    "description": "Fonte modular de 750W com certificação 80 Plus Gold.",
                    "brand": "Outros",
                    "category": "Fontes",
                    "stock_quantity": 3,
                    "reorder_point": 6,
                },

                # Outros
                {
                    "name": "Intel Wi-Fi 6 AX200",
                    "sku": "INT-OUT-001",
                    "description": "Adaptador de rede sem fio Wi-Fi 6 PCIe.",
                    "brand": "Intel",
                    "category": "Outros",
                    "stock_quantity": 14,
                    "reorder_point": 8,
                },
                {
                    "name": "Samsung Monitor 24 polegadas",
                    "sku": "SAM-OUT-001",
                    "description": "Monitor LED Full HD de 24 polegadas.",
                    "brand": "Samsung",
                    "category": "Outros",
                    "stock_quantity": 5,
                    "reorder_point": 8,
                },
            ]

            for data in products:
                product, created = Product.objects.get_or_create(
                    name=data["name"],
                    defaults={
                        "description": data["description"],
                        "brand": brands[data["brand"]],
                        "category": categories[data["category"]],
                        "stock_quantity": data["stock_quantity"],
                        "reorder_point": data["reorder_point"],
                        "sku": f"TMP-{data['name'][:30]}",
                    }
                )

                if created:
                    product.sku = (
                        f"{product.category.code}-"
                        f"{product.brand.code}-"
                        f"{product.pk:05d}"
                    )

                    product.save(update_fields=["sku"])

        print(f"Created {len(brands)} brands.")
        print(f"Created {len(categories)} categories.")
        print(f"Created {len(products)} products.")
