from django.forms import ModelForm
from backend.models import*
class catogaryform(ModelForm):
    class Meta:
        model=pro_catogary
        fields="__all__"

class Productform(ModelForm):
    class Meta:
        model=protable
        fields="__all__"