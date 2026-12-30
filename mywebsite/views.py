<<<<<<< HEAD
from django.shortcuts import get_object_or_404, render, redirect
from django.http import HttpResponse, HttpResponseRedirect
from django.views.decorators.http import require_http_methods
from django.contrib.auth.hashers import check_password, make_password
from django.contrib.auth.decorators import login_required
from user.models import Product, Signup, Inventory, Order

# ------------------ Utility Functions ------------------

from django.http import HttpResponseForbidden

def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.session.get('is_admin', False):
            return view_func(request, *args, **kwargs)
        else:
            return HttpResponseForbidden("Access denied.")
    return wrapper

def _get_cart(request):
    cart = request.session.get('cart', {})
    return cart if isinstance(cart, dict) else {}

def _save_cart(request, cart):
    request.session['cart'] = cart
    request.session.modified = True

def _update_cart(cart, product_id, remove=False):
    pid = str(product_id)
    if remove:
        if pid in cart:
            cart[pid] = cart[pid] - 1 if cart[pid] > 1 else cart.pop(pid)
    else:
        cart[pid] = cart.get(pid, 0) + 1

# ------------------ Authentication Views ------------------

def grid(request):
    if request.method == 'POST':
        password = request.POST.get('password')
        if password:
            request.session['generated_password'] = password
            return redirect('signup')
    return render(request, 'grid.html')

def signup(request):
    if request.method == 'GET':
        generated_password = request.session.pop('generated_password', '')
        return render(request, 'signup.html', {'generated_password': generated_password})

    email = request.POST.get('email','').strip().lower()
    username = request.POST.get('us')
    password = request.POST.get('password')
    masked_pass = '*' * len(password)

    request.session['email'] = email
    request.session['us'] = username
    request.session['mas_pass'] = masked_pass

    error = None
    if not email:
        error = "Email is required!"
    elif not username:
        error = "Username is required!"
    elif not password:
        error = "Password is required!"
    elif len(password) < 6:
        error = "Password must be at least 6 characters."
    elif Signup.objects.filter(email=email).exists():
        error = "Email already exists!"

    if error:
        return render(request, 'signup.html', {
            'error': error,
            'values': {'email': email, 'us': username, 'password': password}
        })

    # ✅ Admin logic: mark ta@gmail.com as admin
    is_admin = True if email.lower() == 'ta@gmail.com' else False

    # ✅ Create user with admin flag
    Signup.objects.create(
        us=username,
        email=email,
        password=make_password(password),
        is_admin=is_admin  # 👈 Add this field in your model
    )

    return redirect('login')

def login(request):
    if request.method == 'GET':
        return render(request, 'login.html')

    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        error_message = None

        # ✅ Case-insensitive email lookup
        user = Signup.objects.filter(email__iexact=email).first()

        if user:
            if check_password(password, user.password):
                # ✅ Set session values
                request.session['customer_id'] = user.sr
                request.session['email'] = user.email
                request.session['is_admin'] = user.is_admin

                # ✅ Role-based redirect
                if user.is_admin:
                    return redirect('customers')  # Admin goes to customers page
                else:
                    return redirect('home')       # Customer goes to home page
            else:
                error_message = "Invalid password. Please try again."
        else:
            error_message = "You have to sign up first."

        return render(request, 'login.html', {'error': error_message})

# ------------------ Product & Cart Views ------------------

@require_http_methods(["GET", "POST"])
def category_collection(request, category_name):
    products = Product.objects.filter(category=category_name)

    if request.method == "POST":
        product_id = request.POST.get('product')
        remove = request.POST.get('remove')
        cart = _get_cart(request)
        _update_cart(cart, product_id, remove=bool(remove))
        _save_cart(request, cart)
        return redirect(request.path)

    return render(request, f"{category_name}.html", {"products": products})

def cart_view(request):
    if request.method == 'POST':
        return render(request, 'success.html')

    cart = _get_cart(request)
    product_ids = cart.keys()
    products = Product.objects.filter(id__in=product_ids)

    cart_items = []
    total_price = 0
    for product in products:
        qty = cart[str(product.id)]
        subtotal = product.price * qty
        cart_items.append({"product": product, "quantity": qty, "subtotal": subtotal})
        total_price += subtotal

    return render(request, "cart.html", {
        "cart_items": cart_items,
        "total_price": total_price
    })
def success(request):
    
    order_id=101
    total_price=2500

    order = request.POST.get('order_id')
    total = request.POST.get('total_amount')

    context={
            'id': order,
            'total':total
    }
    return render(request,'success.html',context)
# ------------------ Admin & Inventory Views ------------------

@admin_required
def inventory(request):
    inv = Inventory.objects.all()
    return render(request, 'inventory.html', {'inventory': inv})

@admin_required
def customers(request):
    s = Signup.objects.all()
    return render(request, 'customers.html', {'s': s})

@admin_required
def add_product(request):
    if request.method == 'POST':
        i = Inventory(
            pid=request.POST['pid'],
            pname=request.POST['pname'],
            cat=request.POST['cat'],
            qua=request.POST['stock'],
            price=request.POST['price'],
            supplier=request.POST['supplier'],
            date=request.POST['date'],
            status=request.POST['status'],
            loc=request.POST['location']
        )
        i.save()
        return redirect('inventory')
    return render(request, 'addproduct.html')

@admin_required
def stockupdate(request):
    if (request.method=='GET'):
        dict1={
            'pid':request.GET.get('pid'),
            'pname':request.GET.get('pname'),
            'cat':request.GET.get('cat'),
            'qua':request.GET.get('qua'),
            'price':request.GET.get('price'),
            'supplier':request.GET.get('supplier'),
            'date':request.GET.get('date'),
            'status':request.GET.get('status'),
            'loc':request.GET.get('loc'),
        }
        return render(request,'update.html',dict1)
      
    if(request.method=='POST'):
        pid=request.POST.get('pid')
        pname=request.POST.get('pname')
        cat=request.POST.get('cat')
        qua=request.POST.get('qua')
        price=request.POST.get('price')
        supplier=request.POST.get('supplier')
        date=request.POST.get('date')
        status=request.POST.get('status')
        loc=request.POST.get('loc')

        try:
           e=Inventory.objects.get(pid=pid)
           e.pname=pname
           e.cat=cat
           e.qua=qua
           e.price=price
           e.supplier=supplier
           e.date=date
           e.status=status
           e.loc=loc
           e.save()
           return HttpResponseRedirect('/inventory')
        except Inventory.DoesNotExist:
            return render(request, 'inventory.html', {'error': 'Record not found'})

@admin_required
def settings(request):
    if request.method == 'GET':
        dict1 = {
            'sr': request.GET.get('sr'),
            'us': request.GET.get('us'),
            'email': request.GET.get('email'),
            'password': request.GET.get('password'),
        }
        return render(request, 'settings.html', dict1)

    if request.method == 'POST':
        sr = request.POST.get('sr')
        name = request.POST.get('us')
        email = request.POST.get('email')
        passw = request.POST.get('password')

        try:
            e1 = Signup.objects.get(sr=sr)
            e1.us = name
            e1.email = email
            e1.password = passw
            e1.save()
            return HttpResponseRedirect('/customers')
        except Signup.DoesNotExist:
            return render(request, 'settings.html', {'error': 'Record not found'})

@admin_required
def myremove(request):
    sr = request.GET.get('sr')
    Signup.objects.filter(sr=sr).delete()
    return redirect('customers')

# ------------------ Miscellaneous Views ------------------

def myfooter(request): return render(request, "footer.html")
def myshow(request): return render(request, 'admindash.html', {'s': Signup.objects.all()})
def mynew(request): return render(request, 'newhome.html')
def myhome(request): return render(request, 'home.html')
def payment(request): return render(request, 'payment.html')
def mycategory(request): return render(request, "category.html")
def mysale(request): return render(request, "sale.html")
def mynav(request): return render(request, "nav.html")
def mynav2(request): return render(request, "nav2.html")
def orders(request): return render(request, 'orders.html')
def payments(request): return render(request, 'payments.html')
def reports(request): return render(request, 'reports.html')
def order_list(request): return render(request, 'orders.html', {'orders': Order.objects.all()})
=======
from django.shortcuts import get_object_or_404, render, redirect
from django.http import HttpResponse, HttpResponseRedirect
from django.views.decorators.http import require_http_methods
from django.contrib.auth.hashers import check_password, make_password
from django.contrib.auth.decorators import login_required
from user.models import Product, Signup, Inventory, Order

# ------------------ Utility Functions ------------------

from django.http import HttpResponseForbidden

def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.session.get('is_admin', False):
            return view_func(request, *args, **kwargs)
        else:
            return HttpResponseForbidden("Access denied.")
    return wrapper

def _get_cart(request):
    cart = request.session.get('cart', {})
    return cart if isinstance(cart, dict) else {}

def _save_cart(request, cart):
    request.session['cart'] = cart
    request.session.modified = True

def _update_cart(cart, product_id, remove=False):
    pid = str(product_id)
    if remove:
        if pid in cart:
            cart[pid] = cart[pid] - 1 if cart[pid] > 1 else cart.pop(pid)
    else:
        cart[pid] = cart.get(pid, 0) + 1

# ------------------ Authentication Views ------------------

def grid(request):
    if request.method == 'POST':
        password = request.POST.get('password')
        if password:
            request.session['generated_password'] = password
            return redirect('signup')
    return render(request, 'grid.html')

def signup(request):
    if request.method == 'GET':
        generated_password = request.session.pop('generated_password', '')
        return render(request, 'signup.html', {'generated_password': generated_password})

    email = request.POST.get('email','').strip().lower()
    username = request.POST.get('us')
    password = request.POST.get('password')
    masked_pass = '*' * len(password)

    request.session['email'] = email
    request.session['us'] = username
    request.session['mas_pass'] = masked_pass

    error = None
    if not email:
        error = "Email is required!"
    elif not username:
        error = "Username is required!"
    elif not password:
        error = "Password is required!"
    elif len(password) < 6:
        error = "Password must be at least 6 characters."
    elif Signup.objects.filter(email=email).exists():
        error = "Email already exists!"

    if error:
        return render(request, 'signup.html', {
            'error': error,
            'values': {'email': email, 'us': username, 'password': password}
        })

    # ✅ Admin logic: mark ta@gmail.com as admin
    is_admin = True if email.lower() == 'ta@gmail.com' else False

    # ✅ Create user with admin flag
    Signup.objects.create(
        us=username,
        email=email,
        password=make_password(password),
        is_admin=is_admin  # 👈 Add this field in your model
    )

    return redirect('login')

def login(request):
    if request.method == 'GET':
        return render(request, 'login.html')

    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        error_message = None

        # ✅ Case-insensitive email lookup
        user = Signup.objects.filter(email__iexact=email).first()

        if user:
            if check_password(password, user.password):
                # ✅ Set session values
                request.session['customer_id'] = user.sr
                request.session['email'] = user.email
                request.session['is_admin'] = user.is_admin

                # ✅ Role-based redirect
                if user.is_admin:
                    return redirect('customers')  # Admin goes to customers page
                else:
                    return redirect('home')       # Customer goes to home page
            else:
                error_message = "Invalid password. Please try again."
        else:
            error_message = "You have to sign up first."

        return render(request, 'login.html', {'error': error_message})

# ------------------ Product & Cart Views ------------------

@require_http_methods(["GET", "POST"])
def category_collection(request, category_name):
    products = Product.objects.filter(category=category_name)

    if request.method == "POST":
        product_id = request.POST.get('product')
        remove = request.POST.get('remove')
        cart = _get_cart(request)
        _update_cart(cart, product_id, remove=bool(remove))
        _save_cart(request, cart)
        return redirect(request.path)

    return render(request, f"{category_name}.html", {"products": products})

def cart_view(request):
    if request.method == 'POST':
        return render(request, 'success.html')

    cart = _get_cart(request)
    product_ids = cart.keys()
    products = Product.objects.filter(id__in=product_ids)

    cart_items = []
    total_price = 0
    for product in products:
        qty = cart[str(product.id)]
        subtotal = product.price * qty
        cart_items.append({"product": product, "quantity": qty, "subtotal": subtotal})
        total_price += subtotal

    return render(request, "cart.html", {
        "cart_items": cart_items,
        "total_price": total_price
    })
def success(request):
    
    order_id=101
    total_price=2500

    order = request.POST.get('order_id')
    total = request.POST.get('total_amount')

    context={
            'id': order,
            'total':total
    }
    return render(request,'success.html',context)
# ------------------ Admin & Inventory Views ------------------

@admin_required
def inventory(request):
    inv = Inventory.objects.all()
    return render(request, 'inventory.html', {'inventory': inv})

@admin_required
def customers(request):
    s = Signup.objects.all()
    return render(request, 'customers.html', {'s': s})

@admin_required
def add_product(request):
    if request.method == 'POST':
        i = Inventory(
            pid=request.POST['pid'],
            pname=request.POST['pname'],
            cat=request.POST['cat'],
            qua=request.POST['stock'],
            price=request.POST['price'],
            supplier=request.POST['supplier'],
            date=request.POST['date'],
            status=request.POST['status'],
            loc=request.POST['location']
        )
        i.save()
        return redirect('inventory')
    return render(request, 'addproduct.html')

@admin_required
def stockupdate(request):
    if (request.method=='GET'):
        dict1={
            'pid':request.GET.get('pid'),
            'pname':request.GET.get('pname'),
            'cat':request.GET.get('cat'),
            'qua':request.GET.get('qua'),
            'price':request.GET.get('price'),
            'supplier':request.GET.get('supplier'),
            'date':request.GET.get('date'),
            'status':request.GET.get('status'),
            'loc':request.GET.get('loc'),
        }
        return render(request,'update.html',dict1)
      
    if(request.method=='POST'):
        pid=request.POST.get('pid')
        pname=request.POST.get('pname')
        cat=request.POST.get('cat')
        qua=request.POST.get('qua')
        price=request.POST.get('price')
        supplier=request.POST.get('supplier')
        date=request.POST.get('date')
        status=request.POST.get('status')
        loc=request.POST.get('loc')

        try:
           e=Inventory.objects.get(pid=pid)
           e.pname=pname
           e.cat=cat
           e.qua=qua
           e.price=price
           e.supplier=supplier
           e.date=date
           e.status=status
           e.loc=loc
           e.save()
           return HttpResponseRedirect('/inventory')
        except Inventory.DoesNotExist:
            return render(request, 'inventory.html', {'error': 'Record not found'})

@admin_required
def settings(request):
    if request.method == 'GET':
        dict1 = {
            'sr': request.GET.get('sr'),
            'us': request.GET.get('us'),
            'email': request.GET.get('email'),
            'password': request.GET.get('password'),
        }
        return render(request, 'settings.html', dict1)

    if request.method == 'POST':
        sr = request.POST.get('sr')
        name = request.POST.get('us')
        email = request.POST.get('email')
        passw = request.POST.get('password')

        try:
            e1 = Signup.objects.get(sr=sr)
            e1.us = name
            e1.email = email
            e1.password = passw
            e1.save()
            return HttpResponseRedirect('/customers')
        except Signup.DoesNotExist:
            return render(request, 'settings.html', {'error': 'Record not found'})

@admin_required
def myremove(request):
    sr = request.GET.get('sr')
    Signup.objects.filter(sr=sr).delete()
    return redirect('customers')

# ------------------ Miscellaneous Views ------------------

def myfooter(request): return render(request, "footer.html")
def myshow(request): return render(request, 'admindash.html', {'s': Signup.objects.all()})
def mynew(request): return render(request, 'newhome.html')
def myhome(request): return render(request, 'home.html')
def payment(request): return render(request, 'payment.html')
def mycategory(request): return render(request, "category.html")
def mysale(request): return render(request, "sale.html")
def mynav(request): return render(request, "nav.html")
def mynav2(request): return render(request, "nav2.html")
def orders(request): return render(request, 'orders.html')
def payments(request): return render(request, 'payments.html')
def reports(request): return render(request, 'reports.html')
def order_list(request): return render(request, 'orders.html', {'orders': Order.objects.all()})
>>>>>>> 0b76cb11e621d57ea5bd5e8622b815ee5bc5fa1b
