from django.shortcuts import render

def index(request):
    # django template을 통해 html파일을 응답(render)
    # project_root/templates/app_name/...
    return render(request, 'second/index.html') # templates 하위 경로만 작성

def hello(request):
    return render(request, 'second/hello.html')