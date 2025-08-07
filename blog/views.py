from django.shortcuts import render, redirect
from .forms import PostForm
from .models import Post
from .filters import PostFilter
from django.core.paginator import Paginator

def post_list(request):
    qs = Post.objects.all().order_by('-published_date')
    f = PostFilter(request.GET, queryset=qs)
    paginator = Paginator(f.qs, 5)  # 5 posts per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'blog/post_list.html', {
        'filter': f,
        'page_obj': page_obj
    })

def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = PostForm()
    return render(request, 'blog/post_form.html', {'form': form})
