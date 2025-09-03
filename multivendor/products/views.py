from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Product
from .forms import ProductForm
from django.contrib.auth.models import User

def index(request):
    # categories = Product.objects.all()
    # featured_products = Product.objects.filter(is_featured=True)[:8]
    # vendors = User.objects.all()[:6]
    # return render(request, "index.html", {
    #     "categories": categories,
    #     "featured_products": featured_products,
    #     "vendors": vendors
    # })
    featured_products = Product.objects.all()[:8]  # example
    return render(request, 'index.html', {'featured_products': featured_products})
    # return render(request,'index.html')

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {'product': product})

@login_required
def vendor_dashboard(request):
    products = Product.objects.filter(vendor=request.user)
    return render(request, 'dashboard.html', {'products': products})

@login_required
def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.vendor = request.user
            product.save()
            return redirect('vendor_dashboard')
    else:
        form = ProductForm()
    return render(request, 'add_product.html', {'form': form})

@login_required
def edit_product(request, pk):
    product = get_object_or_404(Product, pk=pk, vendor=request.user)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('vendor_dashboard')
    else:
        form = ProductForm(instance=product)
    return render(request, 'edit_product.html', {'form': form, 'product': product})

@login_required
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk, vendor=request.user)
    if request.method == 'POST':
        product.delete()
        return redirect('vendor_dashboard')
    return render(request, 'delete_product.html', {'product': product})
