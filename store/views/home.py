
from django.shortcuts import render , redirect , HttpResponseRedirect
from store.models.product import Product
from store.models.category import Category
from django.views import View

# Create your views here.
class Index(View):

    def post(self , request):
        product = request.POST.get('product')
        remove = request.POST.get('remove')
        cart = request.session.get('cart')
        if cart:
            quantity = cart.get(product)
            if quantity:
                if remove:
                    if quantity<=1:
                        cart.pop(product)
                    else:
                        cart[product]  = quantity-1
                else:
                    cart[product]  = quantity+1

            else:
                cart[product] = 1
        else:
            cart = {}
            cart[product] = 1

        request.session['cart'] = cart
        print('cart' , request.session['cart'])
        return redirect('homepage')



    def get(self , request):
        # print()
        return HttpResponseRedirect(f'/store{request.get_full_path()[1:]}')

def store(request):
    cart = request.session.get('cart')
    if not cart:
        request.session['cart'] = {}
    products = None
    categories = Category.get_all_categories()
    categoryID = request.GET.get('category')
    if categoryID:
        products = Product.get_all_products_by_categoryid(categoryID)
    else:
        products = Product.get_all_products();

    data = {}
    data['products'] = products
    data['categories'] = categories

    print('you are : ', request.session.get('email'))
    return render(request, 'index.html', data)




# View for the about us page (about_us.html)
def about_us(request):
    return render(request, 'about_us.html')

# View for the terms and conditions page (terms_and_conditions.html)
def terms_and_conditions(request):
    return render(request, 'terms_and_conditions.html')

def products(request):
    products = Product.get_all_products()  # Fetch all products or filter based on categories if needed
    categories = Category.get_all_categories()
    
    data = {
        'products': products,
        'categories': categories
    }
    
    return render(request, 'index.html', data)  # Render a products template

def services(request):
    return render(request, 'services.html')

# View for the Locations page
def locations(request):
    return render(request, 'locations.html')

def blog(request):
    return render(request,'home.html')