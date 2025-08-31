from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.custom_login, name='login'),
    path('logout/', views.simple_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Transaction
    path('transactions/add/', views.transaction_create, name='transaction_add'),
    
    # Product CRUD
    path('products/add/', views.product_create, name='product_add'),
    path('products/<int:pk>/edit/', views.product_update, name='product_edit'),
    path('products/<int:pk>/delete/', views.product_delete, name='product_delete'),

    # Client CRUD
    path('clients/add/', views.client_create, name='client_add'),
    path('clients/<int:pk>/edit/', views.client_update, name='client_edit'),
    path('clients/<int:pk>/delete/', views.client_delete, name='client_delete'),

    # Supplier CRUD
    path('suppliers/add/', views.supplier_create, name='supplier_add'),
    path('suppliers/<int:pk>/edit/', views.supplier_update, name='supplier_edit'),
    path('suppliers/<int:pk>/delete/', views.supplier_delete, name='supplier_delete'),
] 