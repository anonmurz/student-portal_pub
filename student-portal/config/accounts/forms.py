from django import forms
from homework.models import NotificationSettings

class NotificationSettingsForm(forms.ModelForm):
    class Meta:
        model = NotificationSettings
        fields = ['notify_before_days', 'email_notifications', 'telegram_notifications']
        widgets = {
            'notify_before_days': forms.NumberInput(attrs={'min': 0, 'max': 7}),
        }