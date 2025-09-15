
from django.urls import path, include
from . import views
urlpatterns = [
    # PRODUCT
    path('products/', view=views.product_list),
    path('products/<int:pk>', view = views.product_detail ),
    path('products/create', view = views.create_product),

    # ORDER
    path('orders/', view = views.order_list)
]
