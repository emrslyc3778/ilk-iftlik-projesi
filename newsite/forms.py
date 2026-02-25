from django import forms
from .models import Ekipman
class EkipmanForm(forms.ModelForm):
    class Meta:
        model = Ekipman
        fields ="__all__"
     

