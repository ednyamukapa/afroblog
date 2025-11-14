from django.shortcuts import render, redirect
from .models import Blog, Comments
from django.shortcuts import get_object_or_404
from .forms import CommentsForm

# Create your views here.
def index(request):
    posts = Blog.objects.all()
    carousel = Blog.objects.all().order_by('-id')[:5]
    return render(request, 'index.html', {'posts':posts, 'carousel':carousel})

def blog_detail(request, pk):
    posts = get_object_or_404(Blog, pk=pk)
    comments = posts.comments.all()
    
    if request.method == 'POST':
        form = CommentsForm(request.POST)

        if form.is_valid():
            comments = form.save(commit=False)
            comments.posts = posts
            comments.save()

            return redirect('detail', pk=pk)
    else:
        form = CommentsForm()
    return render(request, 'details.html', {'posts':posts, 'form':form, 'comments':comments})


def post_like(request, pk):
    post = get_object_or_404(Blog, pk=pk)
    post.likes +=1
    post.save()
    return redirect('detail', pk=pk)


def search(request):
    query = request.GET.get('q', '')
    results = Blog.objects.filter(title__icontains=query)
    return render(request, 'search.html', {'query':query, 'results':results})