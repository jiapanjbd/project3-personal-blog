"""Views for the public homepage and the two author forms."""
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EditPostForm, NewPostForm
from .models import BlogPost


def index(request):
    # A visitor should be able to meet the author and read every post without signing in.
    posts = BlogPost.objects.all()
    return render(request, 'blogs/index.html', {'posts': posts})


def post_detail(request, post_id):
    # The full text of one post is public too.
    post = get_object_or_404(BlogPost, id=post_id)
    return render(request, 'blogs/post_detail.html', {'post': post})


@login_required
def new_post(request):
    # On save, add one post and set its owner to the signed-in user.
    if request.method == 'POST':
        form = NewPostForm(data=request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.owner = request.user
            post.save()
            return redirect('blogs:post_detail', post_id=post.id)
    else:
        form = NewPostForm()
    return render(request, 'blogs/new_post.html', {'form': form})


@login_required
def edit_post(request, post_id):
    # The edit view checks the signed-in user against the post owner
    # before processing the form.
    post = get_object_or_404(BlogPost, id=post_id)
    if post.owner != request.user:
        return render(request, 'blogs/denied.html', {'post': post}, status=403)
    if request.method == 'POST':
        form = EditPostForm(instance=post, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('blogs:post_detail', post_id=post.id)
    else:
        form = EditPostForm(instance=post)
    return render(request, 'blogs/edit_post.html', {'form': form, 'post': post})
