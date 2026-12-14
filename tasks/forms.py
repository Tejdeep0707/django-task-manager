from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'priority', 'status', 'due_date']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Task title', 'class': 'input'}),
            'description': forms.Textarea(attrs={'placeholder': 'Description (optional)', 'rows': 3, 'class': 'input'}),
            'priority': forms.Select(attrs={'class': 'input'}),
            'status': forms.Select(attrs={'class': 'input'}),
            'due_date': forms.DateInput(attrs={'type': 'date', 'class': 'input'}),
        }

    def clean_title(self):
        title = self.cleaned_data.get('title', '').strip()
        if not title:
            raise forms.ValidationError('Title is required.')
        return title
