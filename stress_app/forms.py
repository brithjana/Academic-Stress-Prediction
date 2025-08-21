
from django import forms

CHOICES_STAGE = [('High School','High School'),('Undergraduate','Undergraduate'),('Postgraduate','Postgraduate')]
CHOICES_ENV = [('noisy','noisy'),('peaceful','peaceful'),('disrupted','disrupted')]
CHOICES_COPING = [('analyzing the problem with intellect','analyzing the problem with intellect'),('emotional breakdown','emotional breakdown'),('social support','social support')]
CHOICES_HABITS = [('none','none'),('smoking','smoking'),('drinking','drinking')]

class PredictForm(forms.Form):
    Academic_Stage = forms.ChoiceField(choices=CHOICES_STAGE, label="Academic Stage")
    Peer_Pressure = forms.IntegerField(min_value=1, max_value=5, initial=3)
    Academic_Pressure_Home = forms.IntegerField(min_value=1, max_value=5, initial=3)
    Study_Environment = forms.ChoiceField(choices=CHOICES_ENV, label="Study Environment")
    Coping_Strategy = forms.ChoiceField(choices=CHOICES_COPING, label="Coping Strategy")
    Bad_Habits = forms.ChoiceField(choices=CHOICES_HABITS, label="Bad Habits")
    Academic_Competition = forms.IntegerField(min_value=1, max_value=5, initial=3)
