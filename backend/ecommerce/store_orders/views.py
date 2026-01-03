from django.shortcuts import render, redirect
from .models import Order

def checkout(request):
    if request.method == 'POST':
        Order.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            address=request.POST['address']
        )
        return redirect('order_success')

    return render(request, 'store_orders/checkout.html')

def order_success(request):
    return render(request, 'store_orders/success.html')
