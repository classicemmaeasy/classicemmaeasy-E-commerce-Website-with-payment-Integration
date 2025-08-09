from . cart import Cart

#create context processor to make cart available in all templates

def cart(request):
    return {'cart': Cart(request)}  # Return the cart instance to be used in templates