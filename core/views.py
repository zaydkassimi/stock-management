from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count
from django.utils import timezone
from datetime import timedelta
from .models import Product, Client, Supplier, Transaction
from django.contrib import messages
from .forms import ProductForm, ClientForm, SupplierForm, TransactionForm


def custom_login(request):
    if 'logged_out' in request.GET:
        messages.info(request, 'You have been logged out.')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'core/login.html')


@login_required(login_url='login')
def dashboard(request):
    # Get all basic data
    products = Product.objects.all()
    clients = Client.objects.all()
    suppliers = Supplier.objects.all()
    
    # Get dashboard statistics
    # Best selling products (last 30 days)
    thirty_days_ago = timezone.now() - timedelta(days=30)
    best_selling_products = Transaction.objects.filter(
        transaction_type='sale',
        date__gte=thirty_days_ago
    ).values('product__name').annotate(
        total_quantity=Sum('quantity'),
        total_revenue=Sum('total_amount')
    ).order_by('-total_quantity')[:5]
    
    # Best clients (last 30 days)
    best_clients = Transaction.objects.filter(
        transaction_type='sale',
        date__gte=thirty_days_ago
    ).values('client__name').annotate(
        total_purchases=Sum('total_amount'),
        transaction_count=Count('id')
    ).order_by('-total_purchases')[:5]
    
    # Recent transactions
    recent_transactions = Transaction.objects.all().order_by('-date')[:10]
    
    # Total sales for the last 30 days
    total_sales = Transaction.objects.filter(
        transaction_type='sale',
        date__gte=thirty_days_ago
    ).aggregate(total=Sum('total_amount'))['total'] or 0
    
    return render(request, 'core/dashboard.html', {
        'products': products,
        'clients': clients,
        'suppliers': suppliers,
        'best_selling_products': best_selling_products,
        'best_clients': best_clients,
        'recent_transactions': recent_transactions,
        'total_sales': total_sales,
    })

# Product CRUD
@login_required(login_url='login')
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ProductForm()
    return render(request, 'core/form.html', {'form': form, 'title': 'Add Product'})

@login_required(login_url='login')
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ProductForm(instance=product)
    return render(request, 'core/form.html', {'form': form, 'title': 'Edit Product'})

@login_required(login_url='login')
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('dashboard')
    return render(request, 'core/confirm_delete.html', {'object': product, 'type': 'Product'})

# Client CRUD
@login_required(login_url='login')
def client_create(request):
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ClientForm()
    return render(request, 'core/form.html', {'form': form, 'title': 'Add Client'})

@login_required(login_url='login')
def client_update(request, pk):
    client = get_object_or_404(Client, pk=pk)
    if request.method == 'POST':
        form = ClientForm(request.POST, instance=client)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ClientForm(instance=client)
    return render(request, 'core/form.html', {'form': form, 'title': 'Edit Client'})

@login_required(login_url='login')
def client_delete(request, pk):
    client = get_object_or_404(Client, pk=pk)
    if request.method == 'POST':
        client.delete()
        return redirect('dashboard')
    return render(request, 'core/confirm_delete.html', {'object': client, 'type': 'Client'})

# Supplier CRUD
@login_required(login_url='login')
def supplier_create(request):
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = SupplierForm()
    return render(request, 'core/form.html', {'form': form, 'title': 'Add Supplier'})

@login_required(login_url='login')
def supplier_update(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    if request.method == 'POST':
        form = SupplierForm(request.POST, instance=supplier)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = SupplierForm(instance=supplier)
    return render(request, 'core/form.html', {'form': form, 'title': 'Edit Supplier'})

@login_required(login_url='login')
def supplier_delete(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    if request.method == 'POST':
        supplier.delete()
        return redirect('dashboard')
    return render(request, 'core/confirm_delete.html', {'object': supplier, 'type': 'Supplier'})

# Transaction handling
@login_required(login_url='login')
def transaction_create(request):
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Transaction created successfully!')
            return redirect('dashboard')
    else:
        form = TransactionForm()
    return render(request, 'core/form.html', {'form': form, 'title': 'New Transaction'})

def simple_logout(request):
    logout(request)
    return redirect('login')
