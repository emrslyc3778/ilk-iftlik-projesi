from django.urls import path
from . import views
app_name=  "newsite"

urlpatterns = [
    path('',views.anasayfa,name="anasayfa"),
    path('ekipmanlar/', views.ekipman_list,name="ekipmanlar"),
    path('',views.anasayfa,name="anasayfa"),
    path('rasyon/',views.rasyon,name="rasyon"),
    path('uyeol/',views.uye_ol.as_view(),name="uyeol"),
    path('sepet/', views.sepet, name='sepet'),
    path('sepete-ekle/<int:id>/', views.sepete_ekle, name='sepete_ekle'),
    path('sepetten-cikar/<int:id>/', views.sepetten_cikar, name='sepetten_cikar'),
    path('odeme/', views.odeme, name='odeme'),
    path('odeme-tamamla/', views.odeme_tamamla, name='odeme_tamamla'),
    path('ekipman/<int:id>/', views.ekipman_detay, name='ekipman_detay'),
    path('urun-ekle/', views.urunekle, name='urun_ekle'),   
]