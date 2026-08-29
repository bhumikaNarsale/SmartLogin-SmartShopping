from django.db import models 
import datetime
# Create your models here.

class Signup(models.Model):
    sr = models.AutoField(primary_key=True)
    us = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255,default=1)
    is_admin=models.BooleanField(default=False)
    
    @staticmethod
    def get_customer_by_email(email):
        try:
            return Signup.objects.get(email=email)
        except:
            return False


    def isExists(self):
        if Signup.objects.filter(email = self.email):
            return True

        return  False

class Product(models.Model):
    CATEGORY_CHOICES=[
         ('Men','Men'),
         ('Women','Women'),
         ('New','New'),
         ('Accessories','Accessories'),
         ('Kid','Kid'),
         ('Essential','Essential'),
         ('Beauty','Beauty'),
         ('Sale','Sale')

    ]
    name = models.CharField(max_length=50)
    price = models.IntegerField(default=0)
    description = models.CharField(max_length=200, default='' , null=True , blank=True)
    category=models.CharField(max_length=50,choices=CATEGORY_CHOICES,default='Men')
    image = models.ImageField(upload_to=('products_images/'))

    def __self__(self):
        return f"{self.name}({self.category})"

class Order(models.Model):
    PAYMENT_METHODS = [
        ('COD', 'Cash on Delivery'),
        ('UPI', 'UPI'),
        ('CARD', 'Card'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Shipped', 'Shipped'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
    ]

    order_id = models.CharField(max_length=20, unique=True)
    customer_name = models.CharField(max_length=100)
    products = models.TextField()  # You can use ManyToMany if you have a Product model
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=10, choices=PAYMENT_METHODS)
    order_date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')
    shipping_address = models.TextField()

    def __str__(self):
        return f"{self.order_id} - {self.customer_name}"
    
class Inventory(models.Model):
    pid = models.IntegerField(blank=True, null=True)
    pname = models.CharField(max_length=20)
    cat = models.CharField(max_length=20)
    qua = models.IntegerField(blank=True, null=True)
    price= models.IntegerField(blank=True, null=True)
    supplier = models.CharField(max_length=30)
    date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=30)
    loc = models.CharField(max_length=50)