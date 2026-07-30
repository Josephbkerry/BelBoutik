from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Order, OrderItem
from .forms import OrderCreateForm
from cart.cart import Cart


@login_required
def order_create(request):
    cart = Cart(request)
    if len(cart) == 0:
        return redirect('shop:product_list')

    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            
            # Ranpli lòt chan yo otomatikman soti nan kont itilizatè a
            order.first_name = request.user.first_name or request.user.username
            order.last_name = request.user.last_name or ""
            order.email = request.user.email or f"{request.user.username}@belboutik.com"
            
            order.save()

            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity']
                )

            cart.clear()
            return redirect('orders:process_payment', order_id=order.id)
    else:
        form = OrderCreateForm()

    return render(request, 'orders/order/create.html', {'cart': cart, 'form': form})


@login_required
def process_payment(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    total_amount = sum(item.price * item.quantity for item in order.items.all())

    if request.method == 'POST':
        order.paid = True
        order.save()

        for item in order.items.all():
            product = item.product
            product.stock = max(product.stock - item.quantity, 0)
            product.save()

        return render(request, 'orders/payment/success.html', {'order': order})

    return render(request, 'orders/payment/process.html', {'order': order, 'total_amount': total_amount})