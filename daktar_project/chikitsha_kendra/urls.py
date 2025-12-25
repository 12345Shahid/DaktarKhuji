from django.urls import path
from . import views

# mapping the weird function names to urls
urlpatterns = [
    path('daktars/', views.sobai_ke_dekhabo),
    path('book/', views.dorkar_asche),
]
