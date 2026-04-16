from django.urls import path
from .interfaces.views import PreciosTelasView, ServiciosCosturaView

urlpatterns = [
    path('precios-telas/', PreciosTelasView.as_view(), name='precios-telas'),
    path('servicios-costura/', ServiciosCosturaView.as_view(), name='servicios-costura'),
]