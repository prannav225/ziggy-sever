from django.urls import path
from . import views

urlpatterns = [
    path('', views.get_menu, name='get_menu'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login, name='login'),
    path('logout/<str:user_id>/', views.logout, name='logout'),
    path('update-quantity/<int:food_id>/', views.update_quantity, name='update_quantity'),
    path('session-cart/', views.session_cart, name='session_cart_post'),
    path('session-cart/<str:session_id>/', views.session_cart, name='session_cart_get'),
    path('session-cart/clear/<str:session_id>/', views.clear_session_cart, name='clear_session_cart'),
    path('create-order/', views.create_order, name='create_order'),
    path('verify-payment/', views.verify_payment, name='verify_payment'),
    path('orders/<str:user_id>/', views.get_orders, name='get_orders'),
    path('voice/', views.voice_process, name='voice_process'),
]
