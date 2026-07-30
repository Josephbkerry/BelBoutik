from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    # Paj d'accueil prensipal (http://127.0.0.1:8000/)
    path('', views.product_list, name='product_list'),
    
    # Filtre pa kategori (http://127.0.0.1:8000/category/slug-kategori/)
    path('category/<slug:category_slug>/', views.product_list, name='product_list_by_category'),
    
    # Detay yon pwodui (http://127.0.0.1:8000/product/slug-pwodui/)
    path('product/<slug:product_slug>/', views.product_detail, name='product_detail'),
    
    # Ajoute pwodui
    path('add/', views.product_add, name='product_add'),
]