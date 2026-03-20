from django.shortcuts import render, redirect, get_object_or_404
from .models import Article

def home(request):
    articles = Article.objects.all().order_by("created_at")
    return render(request, "apps/home.html", {"articles": articles})

# Create画面を表示する関数
def create(request, id=None):

    if id:
        article = get_object_or_404(Article, id=id)
    else:
        article = None

    if request.method == "POST":

        title = request.POST.get("title")
        subtitle = request.POST.get("subtitle")
        body = request.POST.get("body")
        tag = request.POST.get("tag")

        if article:
            # ⭐更新処理
            article.title = title
            article.subtitle = subtitle
            article.body = body
            article.tag = tag
            article.save()

        else:
            # ⭐新規作成
            Article.objects.create(
                title=title,
                subtitle=subtitle,
                body=body,
                tag=tag
            )

        return redirect("/")

    return render(request, "apps/Create.html", {
        "article": article
    })

# Edit画面を表示する関数
def edit(request, id):
    article = get_object_or_404(Article, id=id)
    return render(request, "apps/Create.html", {
        "article": article
    })

# Article画面を表示する関数
def article(request, id):
    article = get_object_or_404(Article, id=id)
    return render(request, "apps/article.html", {"article": article})


def delete(request, id):
    article = get_object_or_404(Article, id=id)

    if request.method == "POST":
        article.delete()
        return redirect("/")

    return redirect("/")