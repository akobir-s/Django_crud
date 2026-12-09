from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
# Create your views here.


def products_list(request):
    products = Product.objects.all()
    return render(request, 'product/list.html', {'products':products})


def create_product(request):
    if request.method == 'POST':
        Product.objects.create(
            name=request.POST.get('name'),
            price=request.POST.get('price'),
            stock=request.POST.get('stock'),
        )
        return redirect('product_list')
    elif request.method == 'GET':
        return render(request, 'product/create.html')


def update_product(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.price = request.POST.get('price')
        product.stock = request.POST.get('stock')
        product.save()

        return redirect('product_list')

    return render(request, 'product/update.html', {'product': product})


def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        product.delete()
        return redirect('product_list')

    return render(request, 'product/delete.html', {'product': product})