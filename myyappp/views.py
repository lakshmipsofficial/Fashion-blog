from django.shortcuts import render

# Create your views here.
def page1(request):
    return render (request,'index.html')
def page2(request):
    return render (request,'blog.html')
def page3(request):
    return render (request,'about.html')
def page4(request):
    return render (request,'contact.html')