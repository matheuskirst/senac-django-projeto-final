from django.core.management import BaseCommand
from django.db import transaction

from ...enums import StockLevelStatus
from ...models import Product, ProductCategory, StockLevel

class Command(BaseCommand):
    help = "Populate the database with products"

    def handle(self, *args, **options):
        with transaction.atomic():
            # 1. Product categories
            categories_codes = (
                ("Eletrônicos", "ELT"),
                ("Roupas", "RPA"),
                ("Casa e Cozinha", "CSC"),
                ("Alimentos e Bebidas", "ALM"),
                ("Livros e Papelaria", "LVR"),
                ("Saúde e Beleza", "SDB"),
                ("Brinquedos e Jogos", "BRQ"),
                ("Joias e Acessórios", "JIA"),
                ("Produtos para Pets", "PET"),
                ("Material de Escritório", "ESC"),
                ("Outros", "OUT"),
            )


            categories = {
                name: ProductCategory.objects.get_or_create(name=name, sku_code=sku_code)[0]
                for name, sku_code in categories_codes
            }

            # 2. Products
            products_data = (
                ("Smartphone Samsung Galaxy", "Smartphone com 128GB de armazenamento.", "Eletrônicos"),
                ("Notebook Lenovo IdeaPad", "Notebook Intel Core i5 com 16GB de RAM.", "Eletrônicos"),
                ("Fone Bluetooth JBL", "Fone de ouvido sem fio com cancelamento de ruído.", "Eletrônicos"),
                ("Smart TV LG 50", "Smart TV 4K de 50 polegadas.", "Eletrônicos"),
                ("Mouse Logitech", "Mouse sem fio ergonômico.", "Eletrônicos"),

                ("Camiseta Básica", "Camiseta de algodão disponível em vários tamanhos.", "Roupas"),
                ("Calça Jeans", "Calça jeans tradicional de corte moderno.", "Roupas"),
                ("Jaqueta de Couro", "Jaqueta casual de couro sintético.", "Roupas"),
                ("Tênis Esportivo", "Tênis confortável para atividades físicas.", "Roupas"),

                ("Liquidificador", "Liquidificador com capacidade de 2 litros.", "Casa e Cozinha"),
                ("Jogo de Panelas", "Conjunto antiaderente com cinco peças.", "Casa e Cozinha"),
                ("Cafeteira Elétrica", "Cafeteira com capacidade para 30 xícaras.", "Casa e Cozinha"),
                ("Air Fryer", "Fritadeira elétrica sem óleo de 4 litros.", "Casa e Cozinha"),

                ("Café Torrado e Moído", "Pacote de café tradicional de 500g.", "Alimentos e Bebidas"),
                ("Chocolate ao Leite", "Barra de chocolate ao leite de 90g.", "Alimentos e Bebidas"),
                ("Suco de Laranja", "Suco de laranja em embalagem de 1 litro.", "Alimentos e Bebidas"),
                ("Biscoito Integral", "Biscoito integral para consumo diário.", "Alimentos e Bebidas"),

                ("O Pequeno Príncipe", "Livro clássico de Antoine de Saint-Exupéry.", "Livros e Papelaria"),
                ("Caderno Universitário", "Caderno de 200 folhas com capa dura.", "Livros e Papelaria"),
                ("Caneta Esferográfica", "Caneta azul com ponta média de 1.0mm.", "Livros e Papelaria"),

                ("Shampoo Hidratante", "Shampoo para hidratação diária dos cabelos.", "Saúde e Beleza"),
                ("Protetor Solar FPS 50", "Protetor solar facial com proteção FPS 50.", "Saúde e Beleza"),
                ("Creme Hidratante", "Creme hidratante corporal.", "Saúde e Beleza"),

                ("Lego Clássico", "Blocos de montar para estimular a criatividade.", "Brinquedos e Jogos"),
                ("Jogo de Xadrez", "Tabuleiro de xadrez com peças de madeira.", "Brinquedos e Jogos"),
                ("Quebra-Cabeça", "Quebra-cabeça com 1000 peças.", "Brinquedos e Jogos"),

                ("Relógio Masculino", "Relógio analógico com pulseira de aço.", "Joias e Acessórios"),
                ("Colar Feminino", "Colar delicado com pingente de coração.", "Joias e Acessórios"),
                ("Óculos de Sol", "Óculos de sol com proteção UV400.", "Joias e Acessórios"),

                ("Ração para Cães", "Ração para cães adultos em embalagem de 3kg.", "Produtos para Pets"),
                ("Brinquedo para Gatos", "Brinquedo interativo para gatos.", "Produtos para Pets"),
                ("Cama para Cachorro", "Cama confortável e lavável para cães.", "Produtos para Pets"),

                ("Teclado Mecânico", "Teclado mecânico com iluminação RGB.", "Material de Escritório"),
                ("Organizador de Mesa", "Organizador para materiais de escritório.", "Material de Escritório"),
                ("Papel A4", "Pacote com 500 folhas de papel sulfite.", "Material de Escritório"),

                ("Mochila Casual", "Mochila resistente com compartimento para notebook.", "Outros"),
                ("Garrafa Térmica", "Garrafa térmica de aço inoxidável de 1 litro.", "Outros"),
                ("Guarda-Chuva", "Guarda-chuva compacto e resistente.", "Outros"),
            )

            products = [
                Product(
                    name=name,
                    description=description,
                    category=categories[category_name],
                )
                for name, description, category_name in products_data
            ]

            Product.objects.bulk_create(products)

            stock_levels = []

            for product in Product.objects.filter(
                name__in=[item[0] for item in products_data]
            ):
                product_id: int = product.pk
                sku = product.category.sku_code + "_" + f'{product_id:05d}'
                stock_levels.append(
                    StockLevel(
                        product=product,
                        sku=sku,
                        quantity=25,
                        reorder_point=10
                    )
                )

            StockLevel.objects.bulk_create(stock_levels)

        print(f"Created {len(categories)} categories.")
        print(f"Created {len(products)} products.")
        print(f"Created {len(stock_levels)} stock records.")
