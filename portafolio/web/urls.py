from django.urls import path
from .views import inicio, contacto

app_name = "web"
urlpatterns = [
    path('', inicio, name='inicio'),
    # path("registro/", registro_basico, name="registro_basico"),
    path("contacto/", contacto, name="contacto"),
    
]