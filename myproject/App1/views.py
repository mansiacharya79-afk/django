from django.shortcuts import render
def hello(request):
    return render(request,'helloworld/hello.html')
# Create your views here.
