from rest_framework import serializers
from .models import Question, Answer


class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = '__all__' # 모든 필드를 의미 (보안상 노출되면 안되는 필드가 있다면 자제)
        # fields = ['subject', 'content'] # 특정필드만 추가
        # exclude = ['author'] # 특정필드 제외


class AnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = '__all__'