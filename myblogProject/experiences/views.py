from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from .forms import PostModelForm, CommentForm
from .models import Post, Comment

# Create your views here.
def experience(request):
    experiences = Post.objects.all().order_by('-created_at')
    my_paginator = Paginator(experiences, 5)
    page_num = request.GET.get('page')
    experiences = my_paginator.get_page(page_num)
    return render(request, "experience.html", {"experiences" : experiences})

def create(request):
    if request.method == 'POST' or request.method == 'FILES':
        form = PostModelForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('experiences')
    else:
        form = PostModelForm()
    return render(request, 'form_create.html', {'form': form})

def experience_detail(request, id):
    experience = get_object_or_404(Post, pk=id)
    comment_form = CommentForm()
    context = {
        'experience': experience,
        'comment_form': comment_form
    }
    return render(request, 'experience_detail.html', context)

def experience_update(request, id):
    experience = get_object_or_404(Post, pk=id)

    if request.method == 'POST' or request.method == 'FILES':
        form = PostModelForm(request.POST, request.FILES, instance=experience)
        if form.is_valid():
            form.save()
            return redirect('experiences')
    else:   #GET이면
        form = PostModelForm(instance=experience)
        return render(request, 'form_create.html', {'form':form, 'id':id})
    
def experience_delete(request, id):
    experience = Post.objects.get(pk=id)
    experience.delete()
    return redirect('experiences')

# 댓글 작성
def create_comment(request, id):
    filled_form = CommentForm(request.POST)

    if filled_form.is_valid():
        finished_form = filled_form.save(commit=False)
        finished_form.article = get_object_or_404(Post, pk=id)
        finished_form.save()
    return redirect('experience_detail', id)

def update_comment(request, id, com_id):
    comment = Comment.objects.get(id=com_id)
    
    if request.method == "POST": # 사용자가 수정 후 POST 요청을 보냈을 때
        updated_form = CommentForm(request.POST, instance=comment)

        if updated_form.is_valid():
            updated_form.save()
            return redirect('experience_detail', id)
        
    else: # GET 요청일 때
            comment_form = CommentForm(instance=comment)
            context = {'comment_form' : comment_form}
            return render(request, 'comment_update.html', context)
        

def delete_comment(request, id, com_id):
    comment = Comment.objects.get(id=com_id)
    comment.delete()
    return redirect('experience_detail', id)