from django.contrib import admin
from .models import Ekipman
from .models import Ekipman_resim

class Ekipman_resimInline(admin.TabularInline):
    model = Ekipman_resim 
    extra = 3
@admin.register(Ekipman)
class EkipmanAdmin(admin.ModelAdmin):
    inlines = [Ekipman_resimInline]

