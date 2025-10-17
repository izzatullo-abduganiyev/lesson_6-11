from .models import Xodim
from django import forms


class XodimForm(forms.ModelForm):
    age = forms.IntegerField(min_value=18, max_value=65)
    class Meta:
        model = Xodim
        fields = [
            'name', 'age', 'position',
            'salary', 'city', 'joined_at', 'department',
             ]
    

