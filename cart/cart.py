from decimal import Decimal
from django.conf import settings
from shop.models import Product

class Cart:
    """
    Gestionnaire du panier d'achat stocké dans la session de l'utilisateur.
    Respecte l'architecture MVC/MVT et les principes de modularité.
    """
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            # Initialiser un panier vide dans la session
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart

    def add(self, product, quantity=1, override_quantity=False):
        """Ajoute un produit au panier ou met à jour sa quantité."""
        product_id = str(product.id)
        if product_id not in self.cart:
            self.cart[product_id] = {
                'quantity': 0,
                'price': str(product.price)
            }
        
        if override_quantity:
            self.cart[product_id]['quantity'] = quantity
        else:
            self.cart[product_id]['quantity'] += quantity
        
        self.save()

    def save(self):
        # Marquer la session comme modifiée pour s'assurer qu'elle soit sauvegardée
        self.session.modified = True

    def remove(self, product):
        """Retire un produit du panier."""
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def __iter__(self):
        """Boucle sur les éléments du panier pour récupérer les produits depuis la BDD."""
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)
        cart = self.cart.copy()

        for product in products:
            cart[str(product.id)]['product'] = product

        for item in cart.values():
            item['price'] = Decimal(item['price'])
            item['total_price'] = item['price'] * item['quantity']
            yield item

    def __len__(self):
        """Compte le nombre total d'articles dans le panier."""
        return sum(item['quantity'] for item in self.cart.values())

    def get_total_price(self):
        """Calcule le prix total de tous les articles du panier."""
        return sum(Decimal(item['price']) * item['quantity'] for item in self.cart.values())

    def clear(self):
        """Vide le panier de la session."""
        del self.session[settings.CART_SESSION_ID]
        self.save()