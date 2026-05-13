"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from myapp.views import *

urlpatterns = [
   path('admin/', admin.site.urls),
   path("", index),
   path("about", about),
   path("login", login),
   path("register", register),
   path("registerUser", registerUser),
   path("contact", contact),
   path("products", ProductPage),
   path("productsbycategory/<str:category>", ProductsByCategory),
   path("productsbybrand/<str:brand>", ProductsByBrand),
   path("categories",categories),
   path("brands",brandspage),
   path("productsDetails/<int:pid>", ProductsDetails),
   path("storecontact", storecontact),
   path("verifyUser",verifyUser),
   path("logout", logout),
   path("dashboard", Dashboard),
   path("contact", Contact),
   path("wishlist",WishlistPage),
   path("compaire", Compaire),
   path("cart", Cart),
   path("addproductpage", addproductpage),
   path("addproduct", addproduct),
   path("manageproducts", manageproducts),
   path("deleteproduct/<int:id>", deleteproduct),
   path("editproduct/<int:id>", editproduct),
   path("updateproduct", updateproduct),
   path("productimages/<int:id>", productimages),
   path("addtowishlist/<int:id>", addtowishlist),
   path("removefromwishlist/<int:id>",removefromwishlist),
   path("changePassword", changePassword),
   path("search", search),
   path("addtocart", addToCart),
   path("increment/<int:id>",increment),
   path("decrement/<int:id>", decrement),
   path("removecartitem/<int:id>",removecartitem),
   path("placeorder", placeorder),
   path("paymentSuccess",paymentSuccess),
   path("forgotpasswordpage",forgotpasswordpage),
   path("updatepassword", updatepassword),
] + static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
