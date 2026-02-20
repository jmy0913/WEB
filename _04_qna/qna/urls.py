from django.contrib import admin
from django.urls import path, include
from . import views

app_name = 'qna'

urlpatterns = [
    path('', views.index, name='index'),

    path('question/<int:id>', views.question_detail, name='question_detail'),
    path('question/create/', views.question_create, name='question_create'),
    path('question/vote/<int:id>', views.question_vote, name='question_vote'),
    path('question/search/', views.question_search, name='question_search'),
    # 질문 수정/삭제
    path('question/modify/<int:question_id>', views.question_modify, name='question_modify'),
    path('question/delete/<int:question_id>/', views.question_delete, name='question_delete'),

    path('answer/create/<int:question_id>', views.answer_create, name='answer_create'),
    path('answer/delete/<int:id>/', views.answer_delete, name='answer_delete'),
    path('answer/vote/<int:id>', views.answer_vote, name='answer_vote'),
    # 답변 수정
    path('answer/modify/<int:answer_id>/', views.answer_modify, name='answer_modify'),


]