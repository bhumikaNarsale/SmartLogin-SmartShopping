<<<<<<< HEAD
from django.contrib import admin
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Basic pages
    path('', views.myhome, name='home'),
    path('category/', views.mycategory, name='category'),
    path('login/', views.login, name='login'),
    path('signup/', views.signup, name='signup'),
    path('nav/', views.mynav, name='nav'),
    path('nav2/', views.mynav2, name='nav2'),
    path('footer/', views.myfooter, name='footer'),
    path('grid/', views.grid, name='grid_password'),

    # Category views (corrected names)
    path('women/', lambda r: views.category_collection(r, 'Women'), name='women_collection'),
    path('men/', lambda r: views.category_collection(r, 'Men'), name='men_collection'),
    path('kid/', lambda r: views.category_collection(r, 'Kid'), name='kid_collection'),
    path('arrival/', lambda r: views.category_collection(r, 'New'), name='arrival_collection'),
    path('beauty/', lambda r: views.category_collection(r, 'Beauty'), name='beauty_collection'),
    path('essential/', lambda r: views.category_collection(r, 'Essential'), name='essential_collection'),
    path('accessories/', lambda r: views.category_collection(r, 'Accessories'), name='accessories_collection'),
    path('sale/', lambda r: views.category_collection(r, 'Sale'), name='sale_collection'),

    # Cart and orders
    path('cart/', views.cart_view, name='cart'),
    path('orders/', views.order_list, name='order_list'),

    # Inventory and admin
    path('add-product/', views.add_product, name='add_product'),
    path('inventory/', views.inventory, name='inventory'),
    path('customers/', views.customers, name='customers'),
    path('remove/', views.myremove, name='remove_customer'),
    path('update/', views.stockupdate, name='update_product'),
    path('settings/', views.settings, name='settings'),

    # Payments and reports
    path('payments/', views.payments, name='payments'),
    path('reports/', views.reports, name='reports'),
    path('success/<int:order_id>/',views.success,name='success')
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
=======
from django.contrib import admin
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Basic pages
    path('', views.myhome, name='home'),
    path('category/', views.mycategory, name='category'),
    path('login/', views.login, name='login'),
    path('signup/', views.signup, name='signup'),
    path('nav/', views.mynav, name='nav'),
    path('nav2/', views.mynav2, name='nav2'),
    path('footer/', views.myfooter, name='footer'),
    path('grid/', views.grid, name='grid_password'),

    # Category views (corrected names)
    path('women/', lambda r: views.category_collection(r, 'Women'), name='women_collection'),
    path('men/', lambda r: views.category_collection(r, 'Men'), name='men_collection'),
    path('kid/', lambda r: views.category_collection(r, 'Kid'), name='kid_collection'),
    path('arrival/', lambda r: views.category_collection(r, 'New'), name='arrival_collection'),
    path('beauty/', lambda r: views.category_collection(r, 'Beauty'), name='beauty_collection'),
    path('essential/', lambda r: views.category_collection(r, 'Essential'), name='essential_collection'),
    path('accessories/', lambda r: views.category_collection(r, 'Accessories'), name='accessories_collection'),
    path('sale/', lambda r: views.category_collection(r, 'Sale'), name='sale_collection'),

    # Cart and orders
    path('cart/', views.cart_view, name='cart'),
    path('orders/', views.order_list, name='order_list'),

    # Inventory and admin
    path('add-product/', views.add_product, name='add_product'),
    path('inventory/', views.inventory, name='inventory'),
    path('customers/', views.customers, name='customers'),
    path('remove/', views.myremove, name='remove_customer'),
    path('update/', views.stockupdate, name='update_product'),
    path('settings/', views.settings, name='settings'),

    # Payments and reports
    path('payments/', views.payments, name='payments'),
    path('reports/', views.reports, name='reports'),
    path('success/<int:order_id>/',views.success,name='success')
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
>>>>>>> 0b76cb11e621d57ea5bd5e8622b815ee5bc5fa1b
