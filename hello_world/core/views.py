from django.shortcuts import render

def index(request):
    context = {
        "title": "Django example",
    }
    return render(request, "index.html", context)

def wordpress_qa(request):
    context = {
        "title": "WordPress Q&A",
    }
    return render(request, "wordpress_qa.html", context)
