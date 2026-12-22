from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm


# READ - Listar produtos
def product_list(request):
    products = Product.objects.all()

    return render(request, 'products/list.html', {
        'products': products
    })


# READ - Visualizar um produto
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)

    return render(request, 'products/detail.html', {
        'product': product
    })


# CREATE - Cadastrar produto
def product_create(request):
    form = ProductForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('product_list')

    return render(request, 'products/form.html', {
        'form': form
    })


# UPDATE - Editar produto
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    form = ProductForm(request.POST or None, instance=product)

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('product_list')

    return render(request, 'products/form.html', {
        'form': form
    })


# DELETE - Excluir produto
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        product.delete()
        return redirect('product_list')

    return render(request, 'products/delete.html', {
        'product': product
    })