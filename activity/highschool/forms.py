from django import forms
from .models import Post


class PostForm(forms.ModelForm):
    image = forms.ImageField(required=False, widget=forms.FileInput(attrs={
        'accept': 'image/*',
        'class': 'sr-only',
    }))
    
    class Meta:
        model = Post
        fields = ['title', 'author', 'content', 'image']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'block w-full rounded-custom border-slate-300 shadow-sm focus:border-accent focus:ring-accent sm:text-sm',
                'placeholder': 'e.g. Annual Science Fair 2024',
            }),
            'author': forms.TextInput(attrs={
                'class': 'block w-full rounded-custom border-slate-300 shadow-sm focus:border-accent focus:ring-accent sm:text-sm',
                'placeholder': 'Full Name or Department',
            }),
            'content': forms.Textarea(attrs={
                'class': 'block w-full rounded-custom border-slate-300 shadow-sm focus:border-accent focus:ring-accent sm:text-sm',
                'placeholder': 'Write the full details of your announcement here...',
                'rows': 8,
            }),
        }
