from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Post
from .forms import PostForm


def index(request):
    posts = Post.objects.all()
    return render(request, "highschool.html", {'posts': posts})


def cms(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post submitted successfully!')
            return redirect('dashboard')
    else:
        form = PostForm()
    
    return render(request, "cms.html", {'form': form})


def dashboard(request):
    posts = Post.objects.all()
    return render(request, "dashboard.html", {'posts': posts})


def edit_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated successfully!')
            return redirect('dashboard')
    else:
        form = PostForm(instance=post)
    
    return render(request, "cms.html", {'form': form, 'post': post})


def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Post deleted successfully!')
        return redirect('dashboard')
    
    return render(request, "delete_confirm.html", {'post': post})

