from django.contrib import messages
from django.shortcuts import render, redirect
from django.shortcuts import render

from .aws_s3_service import S3Client
from .models import FileUploadForm

s3_client = S3Client()

def upload_file(request):
    if request.method == 'POST':
        form = FileUploadForm(request.POST, request.FILES)
        print(form.__dict__)

        if form.is_valid():
            model = form.save(commit=False)
            print(model.file)
            obj_url = s3_client.upload(form.files['file']) # input:file[name=file] 전송시
            print(obj_url)
            model.file = obj_url
            model.save()
            messages.success(request, """
            🎉파일 업로드 성공🎉
            <a href="{obj_url}">💾업로드된 파일💾</a>을 확인하세요
            """.format(obj_url=obj_url))
            return redirect('app:upload')
    else:
        form = FileUploadForm()
    return render(request, 'app/upload.html', {'form': form})

