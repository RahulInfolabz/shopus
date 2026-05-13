from django.db import models
from django.utils.safestring import mark_safe



# Create your models here.

class Registration(models.Model):
    username = models.CharField(max_length=60)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10, unique=True)
    password = models.CharField(max_length=30)
    role = models.CharField(max_length=20, choices=[('user', 'User'), ('seller', 'Seller')])
    status = models.BooleanField(default=True)
    timestamp = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username


class Categories(models.Model):
    name = models.CharField(max_length=50)
    image = models.ImageField(upload_to="categories")
    icon = models.ImageField(upload_to="categoryIcons", null=True, blank=True)
    timestamp = models.DateTimeField(auto_now=True)

    def CategoryImage(self):
        return mark_safe('<img src={} width="100px">'.format(self.image.url))

    def CategoryIcons(self):
        return mark_safe('<img src={} width="100px">'.format(self.icon.url))

    def __str__(self):
        return self.name


class Brands(models.Model):
    name = models.CharField(max_length=40)
    logo = models.ImageField(upload_to="brands")
    timestamp = models.DateTimeField(auto_now=True)

    def BrandLogo(self):
        return mark_safe('<img src={} width="100px">'.format(self.logo.url))

    def __str__(self):
        return self.name


class Sizes(models.Model):
    sizeChar = models.CharField(max_length=10, unique=True)
    sizeWord = models.CharField(max_length=30, null=True, blank=True)
    timestamp = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.sizeChar

class Tags(models.Model):
    name = models.CharField(max_length=50, unique=True)
    timestamp = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.name

class Color(models.Model):
    name = models.CharField(max_length=100)
    colorcode = models.CharField(max_length=15 , default="#000")
    timestamp = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Products(models.Model):
    seller_id = models.ForeignKey(Registration, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    category = models.ForeignKey(Categories, on_delete=models.CASCADE, null=True, blank=True)
    brand = models.ForeignKey(Brands, on_delete=models.CASCADE, null=True, blank=True)
    price = models.FloatField()
    description = models.TextField()
    image = models.ImageField(upload_to="products")
    sizes = models.ManyToManyField(Sizes)
    tags = models.ManyToManyField(Tags)
    colors = models.ManyToManyField(Color)
    stock = models.IntegerField()
    avgRatings = models.FloatField(default=0)
    reviews = models.IntegerField(default=0)
    isFeatured = models.BooleanField(default=False)
    isTrending = models.BooleanField(default=False)
    timestamp = models.DateTimeField(auto_now=True)
    def ProductPhoto(self):
        return mark_safe('<img src={} width="100px">'.format(self.image.url))

    def __str__(self):
        return self.name


class ProductImages(models.Model):
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    image = models.ImageField(upload_to="productImages")
    timestamp = models.DateTimeField(auto_now=True)
    def ProductImages(self):
        return mark_safe('<img src={} width="100px">'.format(self.image.url))



class Contact(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=30)
    phone = models.CharField(max_length=10)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=[("pending", "pending"),('solved','solved')])
    timestamp = models.DateTimeField(auto_now=True)



class Wishlist(models.Model):
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    user = models.ForeignKey(Registration, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now=True)


class ProductCart(models.Model):
    user = models.ForeignKey(Registration, on_delete=models.CASCADE)
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    size = models.CharField(max_length=20, default="s")
    price = models.FloatField()
    qty = models.IntegerField()
    total = models.FloatField()
    cartStatus = models.IntegerField(default=0)
    orderId = models.IntegerField(default=0)
    timeStamp = models.DateTimeField(auto_now=True)



class Order(models.Model):
    user = models.ForeignKey(Registration, on_delete=models.CASCADE)
    total = models.FloatField()
    paymentMethod = models.CharField(max_length=30, choices=[('online', 'Online'),('cod', 'Cash On Delivery')])
    paymentStatus = models.CharField(max_length=30, choices=[("pending", "Pending"), ("inprogress", "In Progress"), ("completed", "Completed"), ("canceld", "Canceld" )])
    remarks = models.TextField()
    address = models.TextField()
    orderStatus = models.CharField(max_length=30, default="Booked")
    razorpay_order_id = models.CharField(max_length=50, default="", null=True, blank=True)
    timestamp = models.DateTimeField(auto_now=True)