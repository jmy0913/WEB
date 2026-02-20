from django.db import models
from django.contrib.auth.models import User
from django import forms

class Question(models.Model):
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='questions')
    subject = models.CharField(max_length=200) # null=False, blank=False(폼유효성검사)
    content = models.TextField() # null=False, blank=False(폼유효성검사)
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)
    voters = models.ManyToManyField(User, related_name='question_votes')

# django model form클래스: 사용자입력을 위한 모델클래스
# - 입력값처리, 검증기능 수행
# - 입력값을 모델객체 변환

class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ['subject', 'content'] # 사용자 입력을 위한 필드
        # 사용자 화면에 노출될 필드명
        labels = {
            'subject': '제목',
            'content': '내용',
        }


class Answer(models.Model):
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='answers')
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='answers')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)
    voters = models.ManyToManyField(User, related_name='answer_votes')    