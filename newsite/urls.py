from django.urls import path
from . import views
app_name=  "newsite"

urlpatterns = [
    path('ekipmanlar/', views.ekipman_list,name="ekipmanlar"),
    path('',views.anasayfa,name="anasayfa"),
    path('gps/',views.gps,name="gps"),
    path('uyeol/',views.uye_ol.as_view(),name="uyeol"),
    path('sepet/', views.sepet, name='sepet'),
    path('sepete-ekle/<int:id>/', views.sepete_ekle, name='sepete_ekle'),
    path('sepetten-cikar/<int:id>/', views.sepetten_cikar, name='sepetten_cikar'),
]