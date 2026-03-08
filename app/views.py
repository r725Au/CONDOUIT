from django.shortcuts import render, redirect
from .models import Article
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
# Create your views here.

def home(request):

    articles = Article.objects.all().order_by("-created_at")

    paginator = Paginator(articles, 5)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    return render(request, "app/home.html", {
        "page_obj": page_obj
    })

def article(request, id):
    article = Article.objects.get(id=id)
    return render(request, "app/article.html", {"article": article})

def edit(request, id):
    article = Article.objects.get(id=id)
    if request.method == "POST":
        article.title = request.POST["title"]
        article.subtitle = request.POST["subtitle"]
        article.body = request.POST["body"]
        article.tag = request.POST["tag"]
        article.save()
        return redirect("article", id=article.id)

    # GET の場合はフォームに既存データを渡す
    return render(request, "app/edit.html", {"article": article})

    
@login_required
def create(request):

    if request.method == "POST":
        Article.objects.create(
            title = request.POST["title"],
            subtitle = request.POST["subtitle"],
            body = request.POST["body"],
            tag = request.POST["tag"],
            author = request.user,
)
        return redirect("home")

    return render(request, "app/create.html")

def delete(id):
    article = Article.objects.get(id=id)
    article.delete()
    return redirect("home")

def sign_in(request):
    if request.method == "POST":
        username = request.POST.get("email")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user:
            auth_login(request, user)
            return redirect("home")
     
    return render(request, "app/login.html")

def register(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")     
        user=User.objects.create_user(username=email, password=password)
        auth_login(request, user)
        return redirect("home")
    return render(request, "app/register.html")

