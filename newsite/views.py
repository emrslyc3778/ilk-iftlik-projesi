from urllib import request
from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView
from django.urls import reverse,reverse_lazy

from newsite.forms import EkipmanForm
from .models import Ekipman

def anasayfa(request):
    return render(request,"newsite/anasayfa.html")

@login_required(login_url="/login")
def rasyon(request):
    return render(request,"newsite/rasyon.html")

class uye_ol(CreateView):
    form_class=UserCreationForm
    success_url=reverse_lazy("login")    
    template_name="registration/uyeol.html"  
    
@login_required(login_url="/login")
def ekipman_list(request):
    malzemeler=Ekipman.objects.all()
    return render(request, "newsite/ekipmanlar.html",{"malzemeler":malzemeler})

@login_required(login_url="/login")
def ekipman_detay(request, id):
    malzeme = Ekipman.objects.get(id=id)
    return render(request, "newsite/ekipman_detay.html", {"malzeme": malzeme})

@login_required(login_url="/login")
def sepete_ekle(request, id):
    malzeme = Ekipman.objects.get(id=id)
    if "sepet" not in request.session:
        request.session["sepet"] = []
    request.session["sepet"].append(malzeme.id)
    request.session.modified = True
    print("Sepet:", request.session["sepet"])
    return redirect("newsite:ekipmanlar")

@login_required(login_url="/login")
def sepetten_cikar(request, id):
    if "sepet" in request.session:
        request.session["sepet"] = [item for item in request.session["sepet"] if item != id]
        request.session.modified = True
    return redirect("newsite:sepet")

@login_required(login_url="/login")
def sepet(request):
    if "sepet" in request.session:
        malzeme_ids = request.session["sepet"]
        malzemeler = Ekipman.objects.filter(id__in=malzeme_ids)
        for item in malzemeler:
            item.adet = malzeme_ids.count(item.id)
        toplam_fiyat = sum(malzeme.fiyat for malzeme in malzemeler)
        adet = {item.id: malzeme_ids.count(item.id) for item in malzemeler}
    else:
        malzemeler = []
        toplam_fiyat = 0
        adet = {}
    return render(request, "newsite/sepet.html", {"malzemeler": malzemeler, "toplam_fiyat": toplam_fiyat, "adet": adet})

@login_required(login_url="/login")
def odeme(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name","")
        last_name = request.POST.get("last_name", "")
        adress = request.POST.get("adress", "")
        request.session["first_name"] = first_name
        request.session["last_name"] = last_name
        request.session["adress"] = adress
    #if not first_name or not last_name or not adress:
       # message = "Lütfen profil bilgilerinizi doldurun."
       # return render(request, "newsite/odeme.html", {"message": message})
        return redirect("newsite:odeme_tamamla")
    else:
        return render(request, "newsite/odeme.html")
    

@login_required(login_url="/login")  
def odeme_tamamla(request):
    first_name = request.session.get("first_name", "")
    last_name = request.session.get("last_name", "")
    adress = request.session.get("adress", "")
    if "sepet" not in request.session:
        return redirect("newsite:sepet")
    malzeme_ids = request.session["sepet"]
    malzemeler = Ekipman.objects.filter(id__in=malzeme_ids)       
    toplam_fiyat = sum(malzeme.fiyat for malzeme in malzemeler)
    del request.session["sepet"]
    return render(request, "newsite/odeme_tamamla.html",  {"toplam_fiyat": toplam_fiyat, "first_name": first_name, "last_name": last_name, "adress": adress})

@login_required(login_url="/login")
def urunekle(request):
    if request.method == "POST":
        form = EkipmanForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("newsite:ekipmanlar")
    else:
        form = EkipmanForm()
    return render(request, "newsite/urun_ekle.html", {"form": form})



             




