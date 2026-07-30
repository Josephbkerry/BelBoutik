from .cart import Cart

def cart(request):
    try:
        cart_obj = Cart(request)
        return {
            'cart': cart_obj,
            'cart_count': len(cart_obj)
        }
    except Exception:
        return {
            'cart': [],
            'cart_count': 0
        }