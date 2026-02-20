from django.db import models

# Create your models here.

class Post(models.Model):
  title = models.CharField(max_length=100)
  content = models.TextField()
  created_at = models.DateTimeField(auto_now_add=True) # 생성시 현재시간 작성
  updated_at = models.DateTimeField(auto_now=True)  # 수정시 현재시간 작성

  def __str__(self):
    """객체의 내용 확인할 수 있는 문자열로 override"""
    return self.title