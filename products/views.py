
from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm


def product_list(request):
    products = Product.objects.all()
    return render(request, 'product.html', {'products': products})


def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save() # Bazaga saqlaydi
            return redirect('product_list') # Saqlab bo'lgach ro'yxatga qaytaradi
    else:
        form = ProductForm()
    
    return render(request, 'product_form.html', {'form': form})

# 3. Mahsulotni o'chirish
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete() # Bazadan o'chiradi
        return redirect('product_list')
    return render(request, 'product_form_delete.html', {'product': product})