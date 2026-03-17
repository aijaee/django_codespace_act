from django.urls import path
from . import views
from django.views.generic import RedirectView

urlpatterns = [
    path('', views.index, name='index'),
    path('dashboard', views.dashboard, name='dashboard'),
    path('cms', views.cms, name='cms'),
    path('edit/<int:post_id>', views.edit_post, name='edit_post'),
    path('delete/<int:post_id>', views.delete_post, name='delete_post'),
    
    path('dashboard/', RedirectView.as_view(pattern_name='dashboard', permanent=False)),
    path('cms/', RedirectView.as_view(pattern_name='cms', permanent=False)),

    path('dashboard.html', RedirectView.as_view(pattern_name='dashboard', permanent=False)),
    path('cms.html', RedirectView.as_view(pattern_name='cms', permanent=False)),
]