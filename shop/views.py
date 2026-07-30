from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ProductForm
from .models import Category, Product

@login_required
def product_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)

    # Li paramèt URL yo
    is_promo = request.GET.get('promo')
    is_nouveau = request.GET.get('nouveautes')
    search_query = request.GET.get('q')

    # 1. Filtre pa rechèch (q)
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    # 2. Filtre pa kategori
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)

    # 3. Filtre pou Promotions
    if is_promo:
        # Pwodui ki disponib (ou ka ranplase sa pita ak yon filtre sou rabè)
        products = products.filter(available=True)

    # 4. Filtre pou Nouveautés (triye pa -id pou sa ki pi resan yo parèt anvan)
    if is_nouveau:
        products = products.order_by('-id')

    return render(request, 'shop/product_list.html', {
        'category': category,
        'categories': categories,
        'products': products,
        'search_query': search_query,
        'is_promo': is_promo,
        'is_nouveau': is_nouveau,
    })


def product_detail(request, product_slug):
    product = get_object_or_404(Product, slug=product_slug, available=True)
    # Pwodui ki nan menm kategori a pou afiche kòm "Produits similaires"
    similar_products = Product.objects.filter(category=product.category, available=True).exclude(id=product.id)[:4]
    
    return render(request, 'shop/product_detail.html', {
        'product': product,
        'similar_products': similar_products,
    })


@login_required
def product_add(request):
    if not request.user.is_staff:
        return redirect('shop:product_list')

    form = ProductForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        product = form.save()
        return redirect('shop:product_detail', product_slug=product.slug)

    return render(request, 'shop/product_add.html', {'form': form})