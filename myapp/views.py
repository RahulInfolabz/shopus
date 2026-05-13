import razorpay
from django.conf import settings
from django.shortcuts import render, redirect
from myapp.models import *
from django.contrib import messages


def checkSession(request):
    context = {}
    if request.session.get("login_id"):
        login_id = request.session.get("login_id")
        user = Registration.objects.get(id=login_id)
        wishlist_count = len(Wishlist.objects.filter(user=login_id))
        cart_count = len(ProductCart.objects.filter(user=login_id, cartStatus=0, qty__gt=0))

        context = {
            "userdetails" : user,
            "wishlist_count": wishlist_count,
            "cart_count" :cart_count
        }
        return context
    else:
        return  context


def index(request):
    context = checkSession(request)
    categories = Categories.objects.all()
    brands = Brands.objects.all()
    newproducts = Products.objects.all().order_by("timestamp")[0:8]
    trendingproducts = Products.objects.filter(isTrending=True)[0:8]

    context.update({
        "categories" : categories,
        "brands" : brands,
        "newproducts" : newproducts,
        "trendingproducts" : trendingproducts,
    })
    return render(request, "index.html",context)

def about(request):
    context = checkSession(request)
    return render(request, "about.html", context)

def categories(request):
    context = checkSession(request)
    categories = Categories.objects.all()
    context.update({
        "categories": categories
    })
    return render(request, "product-categories.html", context)


def brandspage(request):
    context = checkSession(request)
    brands = Brands.objects.all()
    context.update({
        "brands": brands
    })
    return render(request, "product-brands.html", context)


def login(request):
    return render(request, "login.html")


def verifyUser(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        print(email)
        print(password)

        try:
            userdata = Registration.objects.get(email=email, password=password)
            request.session["login_id"] = userdata.id
            request.session["login_name"] = userdata.username
            request.session["login_email"] = userdata.email
            request.session["login_role"] = userdata.role

            messages.success(request, "Login Successful.")
            return redirect(index)
        except:
            messages.success(request, "Invalid Details.")
            return redirect(login)

    return render(request, "login.html")


def logout(request):
    try:
        del request.session["login_id"]
        del request.session["login_name"]
        del request.session["login_email"]
        del request.session["login_role"]

        messages.success(request,"Logout successful")
        return redirect(login)
    except:
        pass
    return render(request, "index.html")


def register(request):
    return render(request, "create-account.html")


def registerUser(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        role = request.POST.get("role")
        password = request.POST.get("password")

        if Registration.objects.filter(email=email).exists():
            messages.success(request,"Account all ready exists.")
            return redirect(register)

        try:
            user = Registration(username=username, email=email, phone=phone, password= password, role=role)
            user.save()
            messages.success(request,"Register Successful.")
            return redirect(index)
        except:
            messages.success(request,"Some error occurd")
            return redirect(register)

    return render(request, "create-account.html")



def contact(request):
    context = checkSession(request)
    return render(request, "contactus.html", context)


def storecontact(request):
    if request.method == "POST":
        fname= request.POST.get("fname")
        email= request.POST.get("email")
        phone= request.POST.get("phone")
        subject= request.POST.get("subject")
        message= request.POST.get("message")

        insertcontact = Contact(name=fname,email=email, phone=phone, subject=subject, message=message)
        insertcontact.save()

        return render(request, "index.html")

    return render(request, "contactus.html")

from django.db.models import Q


def ProductPage(request):
    context = checkSession(request)
    products  =  Products.objects.all()

    if request.method == "GET":
        category = request.GET.getlist("category")
        brand = request.GET.getlist("brand")
        tag = request.GET.getlist("tag")
        color = request.GET.getlist("color")
        size = request.GET.getlist("size")

        if category:
            products = Products.objects.filter(category__id__in=category).distinct()

        if brand:
            products = Products.objects.filter(brand__id__in=brand).distinct()

        if tag:
            products = Products.objects.filter(tags__id__in=tag).distinct()

        if color:
            products = Products.objects.filter(colors__id__in=color).distinct()

        if size:
            products = Products.objects.filter(sizes__id__in=size).distinct()

    context.update({
        "categories" : Categories.objects.all(),
        "sizes" : Sizes.objects.all(),
        "brands" : Brands.objects.all(),
        "tags" : Tags.objects.all(),
        "colors" : Color.objects.all(),
        "products" : products,
    })
    return render(request, "product-sidebar.html", context)


def ProductsDetails(request, pid):
    context = checkSession(request)
    details = Products.objects.get(id=pid)
    images = ProductImages.objects.filter(product=pid)

    context.update({
        "details" : details,
        "images" : images,
    })
    return render(request, "product-info.html", context)



def ProductsByCategory(request, category):
    context = checkSession(request)
    print(category)  # fashion
    #                               #fashion=fashion
    category = Categories.objects.get(name=category)
    categories = Categories.objects.all()
    products = Products.objects.filter(category=category.id)
    print(products)

    context.update({
        "products" :products,
        "categories" : categories
    })
    return render(request, "category-products.html", context)




def ProductsByBrand(request, brand):
    context = checkSession(request)
    brand = Brands.objects.get(name=brand)
    brands = Brands.objects.all()
    products = Products.objects.filter(brand=brand.id)
    print(products)

    context.update({
        "products" :products,
        "brands" : brands
    })
    return render(request, "brand-products.html", context)



def Dashboard(request):
    context = checkSession(request)
    wishlist = Wishlist.objects.filter(user=request.session.get("login_id"))
    myorders = Order.objects.filter(user=request.session.get("login_id"))
    orderscount = len(myorders)
    wishlistcount = len(wishlist)
    context.update({"wishlist":wishlist, "myorders" : myorders, "orderscount" : orderscount, "wishlistcount" : wishlistcount})

    return render(request, "user-profile.html", context)


def Contact(request):
    context = checkSession(request)
    return render(request, "contactus.html", context)


def WishlistPage(request):
    context = checkSession(request)
    login_id = request.session.get("login_id")

    products = Wishlist.objects.filter(user=login_id)

    context.update({
        "products" : products
    })

    return render(request, "wishlist.html", context)


def Compaire(request):
    return render(request, "compaire.html")

def Cart(request):
    context = checkSession(request)
    login_id = request.session.get("login_id")
    cartitems = ProductCart.objects.filter(user=login_id, cartStatus=0, qty__gt=0)

    finaltotal = 0
    if cartitems:
        for item in cartitems:
            finaltotal = finaltotal + item.total

    context.update({
        "cartitems" : cartitems,
        "finaltotal" : finaltotal
    })
    return render(request, "cart.html", context)



def addproductpage(request):
    context = checkSession(request)
    categories = Categories.objects.all()
    sizes = Sizes.objects.all()
    brands = Brands.objects.all()
    colors = Color.objects.all()
    tags = Tags.objects.all()
    context.update({
        "categories" : categories,
        "sizes" : sizes,
        "brands" : brands,
        "colors": colors,
        "tags" : tags
    })
    return render(request, "seller-addproduct.html", context)

def addproduct(request):
    login_id = request.session.get("login_id")

    if request.method == "POST":
        name = request.POST.get("name")
        category = request.POST.get("category")
        brand = request.POST.get("brand")
        price = request.POST.get("price")
        stock = request.POST.get("stock")
        image = request.FILES.get("image")
        description = request.POST.get("description")

        colors = request.POST.getlist("colors")
        sizes = request.POST.getlist("sizes")
        tags = request.POST.getlist("tags")

        product = Products.objects.create(
            seller_id_id=login_id,
            category_id=category,
            brand_id=brand,
            name=name,
            price=price,
            description=description,
            image=image,
            stock=stock,
            avgRatings=0,
            reviews=0,
            isFeatured=False,
            isTrending=False
        )

        if sizes:
            product.sizes.set(sizes)
        if tags:
            product.tags.set(tags)
        if colors:
            product.colors.set(colors)

        return redirect(addproductpage)

    return render(request, "seller-addproduct.html")

def manageproducts(request):
    context = checkSession(request)
    login_id = request.session.get("login_id")
    products = Products.objects.filter(seller_id=login_id)
    print(products)
    context.update({
        "products" : products
    })
    return render(request, "seller-manage-products.html", context)


def deleteproduct(request, id):
    product = Products.objects.get(id=id)
    product.delete()
    return redirect(manageproducts)


def editproduct(request, id):
    context = checkSession(request)
    product = Products.objects.get(id=id)
    categories = Categories.objects.all()
    sizes = Sizes.objects.all()
    brands = Brands.objects.all()
    colors = Color.objects.all()
    tags = Tags.objects.all()

    context.update({
        "categories": categories,
        "sizes": sizes,
        "brands": brands,
        "colors": colors,
        "tags": tags,
        "product" : product
    })
    return render(request, "seller-edit-product.html",context)


def updateproduct(request):
    if request.method == "POST":
        pid= request.POST.get("pid")
        product = Products.objects.get(id=pid)

        product.name = request.POST.get("name")
        product.category = Categories(id=request.POST.get("category"))
        product.brand = Brands(id=request.POST.get("brand"))
        product.price = request.POST.get("price")
        product.description = request.POST.get("description")
        product.stock = request.POST.get("stock")
        product.isFeatured = True if request.POST.get("featured")=="True" else False
        product.isTrending = True if request.POST.get("trending")=="True" else False

        print(request.POST.get("trending"))
        print(request.POST.get("featured"))

        if request.FILES.get("image"):
            product.image = request.FILES.get("image")
        product.save()

        product.colors.set(request.POST.getlist("colors"))
        product.sizes.set(request.POST.getlist("sizes"))
        product.tags.set(request.POST.getlist("tags"))

        messages.success(request, "Product Updated Successful")
        return redirect(manageproducts)
    return redirect(manageproducts)


def productimages(request, id):
    context = checkSession(request)
    images = ProductImages.objects.filter(product=id)
    print(images)

    context.update({
        "images" : images
    })
    return render(request, "seller-product-images.html", context)


def addtowishlist(request, id):
    login_id = request.session.get("login_id")

    if Wishlist.objects.filter(product=id).exists():
        messages.success(request, "This item all ready present in wishlist.")
        return redirect(ProductPage)

    product = Products.objects.get(id=id)
    user = Registration.objects.get(id=login_id)

    storeintowishist = Wishlist(product=product, user=user)
    storeintowishist.save()

    messages.success(request, "Product added in to wishlist.")

    return redirect(WishlistPage)


def removefromwishlist(request, id):
    removeitem = Wishlist.objects.get(id=id)
    removeitem.delete()
    messages.success(request, "Item removed from wishlist.")
    return redirect(WishlistPage)



def changePassword(request):
    if request.method == "POST":
        login_id = request.session.get("login_id")
        current = request.POST.get("current")
        new = request.POST.get("new")
        confirm = request.POST.get("confirm")

        user = Registration.objects.get(id=login_id)

        if user.password != current:
            messages.success(request, "Current password is incorrect")
            return redirect(Dashboard)

        if new != confirm:
            messages.success(request, "new password & confirm passowrd didn't match")
            return redirect(Dashboard)

        user.password = new
        user.save()

        messages.success(request, "password updated")
        return redirect(Dashboard)

from django.db.models import Q

def search(request):
    context = checkSession(request)
    query = request.GET.get("query")
    products = []
    if query:
        products = Products.objects.filter(Q(name__icontains=query) | Q(category__name__icontains=query) | Q(brand__name__icontains=query))
        context.update({
            "products" : products,
            "query" : query
        })
        return render(request, "search.html", context)

    return render(request, "search.html", context)


def addToCart(request):
    context = checkSession(request)
    if request.method == "POST":
        pid = request.POST.get("pid")
        price = request.POST.get("price")
        size = request.POST.get("size")
        qty = request.POST.get("qty")
        total = int(qty) * float(price)

        size = Sizes.objects.get(id=size)

        login_id = request.session.get("login_id")

        existsCartItem = ProductCart.objects.filter(user=login_id, product=pid, cartStatus=0).first()
        print(existsCartItem)
        if existsCartItem:
            existsCartItem.qty += int(qty)
            existsCartItem.total += total
            existsCartItem.save()
            messages.success(request, "Item added to cart.")
            return redirect(Cart)


        insetToCart = ProductCart(user=Registration(id=login_id), product=Products(id=pid), price=price, qty=qty, size=size.sizeChar, total=total)
        insetToCart.save()
        messages.success(request, "Item added to cart")
        return redirect(Cart)
    return render(request, "cart.html", context)



def decrement(request, id):
    cartitem = ProductCart.objects.get(id=id)
    if cartitem:
        cartitem.qty -=1
        cartitem.total -= cartitem.price
        cartitem.save()
        return redirect(Cart)

def increment(request, id):
    cartitem = ProductCart.objects.get(id=id)
    if cartitem:
        cartitem.qty += 1
        cartitem.total += cartitem.price
        cartitem.save()
        return redirect(Cart)


def removecartitem(request, id):
    cartitem = ProductCart.objects.get(id=id)
    cartitem.delete()
    return redirect(Cart)



def placeorder(request):
    if request.method == "POST":
        login_id = request.session.get("login_id")
        total = request.POST.get("total")
        paymentMethod = request.POST.get("paymentMethod")
        address = request.POST.get("address")
        remarks = request.POST.get("remarks")


        usercart = ProductCart.objects.filter(user=Registration(id=login_id), cartStatus=0, qty__gt=0)

        print(login_id)
        print(total)
        print(paymentMethod)
        print(address)
        print(remarks)

        if paymentMethod == "online":
            # Get Razorpay Client
            client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_SECRET_KEY))

            # Convert our rupee into paisa
            order_amount = int(float(total) * 100)

            # Creating razorpay order
            razorpay_order = client.order.create({
                "amount": order_amount,
                "currency": "INR",
                "receipt": f"order_rcptid_{login_id}",
                "payment_capture": "1",
            })

            insertOrder = Order(
                user=Registration(id=login_id),
                total=total,
                paymentMethod=paymentMethod,
                paymentStatus="completed",
                remarks=remarks,
                address=address,
                razorpay_order_id=razorpay_order['id'],
            )
            insertOrder.save()

            for item in usercart:
                item.cartStatus = 1
                item.orderId = insertOrder.id
                item.save()

            context = {
               "razorpay_order_id": razorpay_order['id'],
               "amount": order_amount,
               "key": settings.RAZORPAY_KEY_ID,
               "currency": "INR",
            }
            return render(request,"payment.html", context)

        elif paymentMethod == "cod":
            insertOrder = Order(user=Registration(id=login_id), total=float(total), paymentMethod="cod", paymentStatus="pending", remarks=remarks, address=address)
            insertOrder.save()

            for item in usercart:
                item.cartStatus = 1
                item.orderId = insertOrder.id
                item.save()

            return redirect(index)

        return redirect(Cart)

    return render(request, "cart.html")

def paymentSuccess(request):
    return redirect("/")


def forgotpasswordpage(request):
    return render(request, "forgotpassword.html")


def updatepassword(request):
    if request.method == 'POST':
        username = request.POST.get('email')

        try:
            user = Registration.objects.get(email=username)

        except Registration.DoesNotExist:
            user = None

        if user is not None:
            #################### Password Generation ##########################
            import random
            letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's',
                       't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L',
                       'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
            numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
            symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

            nr_letters = 6
            nr_symbols = 1
            nr_numbers = 3
            password_list = []

            for char in range(1, nr_letters + 1):
                password_list.append(random.choice(letters))

            for char in range(1, nr_symbols + 1):
                password_list += random.choice(symbols)

            for char in range(1, nr_numbers + 1):
                password_list += random.choice(numbers)

            print(password_list)
            random.shuffle(password_list)
            print(password_list)

            password = ""  #we will get final password in this var.
            for char in password_list:
                password += char

            ##############################################################


            msg = "hello here it is your new password  "+password   #this variable will be passed as message in mail

            ############ code for sending mail ########################

            from django.core.mail import send_mail

            send_mail(
                'Your New Password',
                msg,
                'rahulinfolabz@gmail.com',
                [username],
                fail_silently=False,
            )

            #now update the password in model
            cuser = Registration.objects.get(email=username)
            cuser.password = password
            cuser.save(update_fields=['password'])

            print('Mail sent')
            messages.info(request, 'mail is sent successfully to your registered email')
            return redirect(index)
        else:
            messages.info(request, 'This account does not exist')
    return redirect(index)



