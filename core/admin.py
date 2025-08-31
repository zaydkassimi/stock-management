from django.contrib import admin
from .models import Product, Client, Supplier

# Register your models here.
admin.site.register(Product)
admin.site.register(Client)
admin.site.register(Supplier)
