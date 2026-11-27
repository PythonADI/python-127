from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from social.models import Post
from social.forms import PostCreationForm, CommentCreationForm

def friends_view(request):
    # how to get friends list from database
    # in which HTML should we render this friends list
    return HttpResponse("Friends")

@login_required
def blog_view(request):
    # how to get posts from database
    # in which HTML should we render this posts 
    form = PostCreationForm()
    
    if request.POST:
        form = PostCreationForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect("blog")
        
    return render(
        request, 
        "blog.html", 
        {
            "post_form": form,
            "comment_form": CommentCreationForm(),
            "posts": Post.objects.all()
        }
    )

@login_required
def comment_on_post(request):
    if not request.POST:
        return redirect("home")
    
    form = CommentCreationForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        post_id = request.POST.get("post_id")
        comment.post = get_object_or_404(Post, pk=post_id)
        comment.author = request.user
        comment.save()
        return redirect("blog")
