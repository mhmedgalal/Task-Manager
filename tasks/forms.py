from django import forms
from django.contrib.auth.forms import AuthenticationForm
from datetime import date, timedelta
from .models import Task


class TaskForm(forms.ModelForm):

    class Meta:
        model = Task
        fields = ['title', 'description', 'status', 'priority', 'due_date']

    def clean_due_date(self):
        due_date = self.cleaned_data.get("due_date")

        # لو ما حطوش تاريخ، ماشي
        if not due_date:
            return due_date

        today = date.today()
        max_date = today + timedelta(days=30)

        # لو بيعدل مهمة وما غيرش التاريخ، ماشي
        if self.instance.pk and self.instance.due_date == due_date:
            return due_date

        # لو التاريخ خارج النطاق، أرجع خطأ
        if not (today <= due_date <= max_date):
            raise forms.ValidationError("Due date must be between today and the next 30 days.")

        return due_date


class CustomAuthenticationForm(AuthenticationForm):
    username = forms.CharField(
        label="Username",
        widget=forms.TextInput(attrs={
            "class": "form-control form-control-lg login-input",
            "placeholder": "Enter your username",
            "autofocus": True,
        }),
    )
    password = forms.CharField(
        label="Password",
        strip=False,
        widget=forms.PasswordInput(attrs={
            "class": "form-control form-control-lg login-input",
            "placeholder": "Enter your password",
        }),
    )
