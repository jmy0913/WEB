from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.db import models

### Models ###
class UserDetail(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    # 확장하고자하는 사용자 필드
    birthday = models.DateField(null=True, blank=True) # null(DB 테이블/컬럼), blank(Form validation)
    profile = models.ImageField(upload_to='profile/', null=True, blank=True)


### Forms ###
class UserForm(UserCreationForm):
    """
    UserCreationForm은 username, password1, password2 필드 제공
    """
    email = forms.EmailField(label='이메일') # not null
    birthday = forms.DateField(label='생일', required=False) # nullable
    profile = forms.ImageField(label='프로필', required=False) # nullable

    # signup overriding 필수
    # settings.py에 ACCOUNT_SIGNUP_FORM_CLASS = 'app.models.UserForm' 등록할 것!
    def signup(self, request, user):
        form = UserForm(request.POST, request.FILES) # request.FILES : multipart 전송
        # print(form) # username, email, birthdate 확인 (password)
        if form.is_valid():
            user.email = self.cleaned_data['email']
            user.save()

            # 확장된 필드처리
            birthday = self.cleaned_data['birthday']
            profile = self.cleaned_data['profile']
            print(birthday)
            print(profile)

            # app_userdetail 테이블 저장
            userdetail = UserDetail.objects.create(
                user=user,
                birthday=birthday,
                profile=profile
            )
        return user

    class Meta:
        model= User
        fields = ('username', 'password1', 'password2', 'email')