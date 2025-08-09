from django.shortcuts import render, get_object_or_404
from .cart import Cart  # Assuming you have a Cart class defined in cart/cart.py
from appstore.models import Product  # Assuming you have a Product model defined in appstore/models.py
from django.http import JsonResponse
# Create your views here.


def cart_summary(request):
    return render(request, 'cart_summary.html', {})

# post or create
def cart_add(request, product_id):
    # get the cart
    cart = Cart(request)
    # test for post
    if request.POST.get('action') == 'post':
        #get stuff
        product_id = int(request.POST.get('product_id'))
        #lookup product in DB
        product = get_object_or_404(Product, id=product_id)
        # save to session
        cart.add(product=product)

def cart_delete(request, product_id):
    pass

# put or update
def cart_update(request, product_id):
    pass