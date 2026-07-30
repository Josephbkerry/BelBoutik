from django.core.management.base import BaseCommand
from django.utils.text import slugify
from shop.models import Category, Product


class Command(BaseCommand):
    help = 'Ranpli baz done BelBoutik la ak kategori ak pwodwi elektwonik yo'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING('Kòmansman chajman done yo...'))

        catalog_data = {
            'Smartphones': [
                {
                    'name': 'iPhone 15 Pro Max 256GB',
                    'price': 1199.99,
                    'description': 'Pwisans A17 Pro, bwat titanium, kamera 48 MP ak zoom optik 5x.',
                    'stock': 15,
                },
                {
                    'name': 'Samsung Galaxy S24 Ultra',
                    'price': 1299.99,
                    'description': 'Ekran Dynamic AMOLED 2X 120Hz, S-Pen enkli, Galaxy AI entegre.',
                    'stock': 10,
                },
                {
                    'name': 'Google Pixel 8 Pro',
                    'price': 899.99,
                    'description': 'Meyè foto ak Tensor G3 ak AI avanse Google pou tretman imaj.',
                    'stock': 8,
                },
            ],
            'Ordinateurs': [
                {
                    'name': 'MacBook Air 15 M2',
                    'price': 1299.00,
                    'description': 'Chip M2, 8GB RAM, 256GB SSD, bèl ekran Liquid Retina 15.3 pous.',
                    'stock': 6,
                },
                {
                    'name': 'Dell XPS 13 OLED',
                    'price': 1399.00,
                    'description': 'Intel Core i7 13th Gen, 16GB RAM, 512GB SSD, ekran tactile 4K.',
                    'stock': 5,
                },
                {
                    'name': 'HP Pavilion Gaming 15',
                    'price': 799.99,
                    'description': 'Ryzen 5, 16GB RAM, GTX 1650, pafè pou etid ak ti jwèt rapid.',
                    'stock': 12,
                },
            ],
            'Casques': [
                {
                    'name': 'Sony WH-1000XM5',
                    'price': 398.00,
                    'description': 'Rediksyon bwi ki pi pwofesyonèl sou mache a, batri 30h otonomi.',
                    'stock': 20,
                },
                {
                    'name': 'AirPods Max',
                    'price': 549.00,
                    'description': 'Son Hi-Fi avanse, mòd transparans, ak bèl konsepsyon aliminyòm.',
                    'stock': 7,
                },
                {
                    'name': 'JBL Tune 760NC',
                    'price': 129.95,
                    'description': 'Casque Bluetooth ak bass Pure Bass JBL ak rediksyon bwi aktif.',
                    'stock': 25,
                },
            ],
            'Montres connectées': [
                {
                    'name': 'Apple Watch Series 9',
                    'price': 399.00,
                    'description': 'Kaptè sante avanse, double tap gesture, ak ekran toujou limen ki pi klere.',
                    'stock': 14,
                },
                {
                    'name': 'Samsung Galaxy Watch 6',
                    'price': 299.99,
                    'description': 'Suivi de sommeil avanse, analiz konpozisyon kòporèl, bèl kadran won.',
                    'stock': 18,
                },
            ],
            'Caméras': [
                {
                    'name': 'Sony Alpha 7 IV',
                    'price': 2498.00,
                    'description': 'Kamera plein format 33 MP, videyo 4K 60p, miz au point autofocus rapid.',
                    'stock': 4,
                },
                {
                    'name': 'GoPro HERO12 Black',
                    'price': 399.99,
                    'description': 'Caméra d\'action étanche, stabilisasyon HyperSmooth 6.0, videyo 5.3K.',
                    'stock': 15,
                },
            ],
            'Accessoires': [
                {
                    'name': 'Anker PowerBank 20000mAh',
                    'price': 49.99,
                    'description': 'Chajè potatif ultra rapid ak pò USB-C Power Delivery 20W.',
                    'stock': 50,
                },
                {
                    'name': 'Support Laptop Aliminyòm',
                    'price': 29.99,
                    'description': 'Sipò konfòtab reglabl pou vantilasyon ak bon pozisyon sou biwo w.',
                    'stock': 40,
                },
            ],
        }

        created_categories = 0
        created_products = 0

        for cat_name, products_list in catalog_data.items():
            cat_slug = slugify(cat_name)
            category, cat_created = Category.objects.get_or_create(
                name=cat_name,
                defaults={'slug': cat_slug}
            )
            if cat_created:
                created_categories += 1

            for prod_data in products_list:
                prod_slug = slugify(prod_data['name'])
                
                product, prod_created = Product.objects.get_or_create(
                    category=category,
                    name=prod_data['name'],
                    defaults={
                        'slug': prod_slug,
                        'price': prod_data['price'],
                        'description': prod_data['description'],
                        'stock': prod_data['stock'],
                        'available': True,
                    }
                )
                if prod_created:
                    created_products += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Siksè! Nou kreye {created_categories} nouvo kategori ak {created_products} pwodwi nan baz done a.'
            )
        )