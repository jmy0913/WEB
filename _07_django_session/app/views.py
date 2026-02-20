from datetime import datetime

from django.shortcuts import render, redirect


# Create your views here.
def index(request):
    # username = request.session['username'] # key가 없으면 에러 발생
    username = request.session.get('username') # 기본값 처리가능
    print('username:', username)

    if username:
        request.session.set_expiry(60)  # 60초 (1분) 후 세션 만료

    return render(request, 'app/index.html')

def set_session(request):
    # POST 요청으로 받은 데이터 세션에 저장
    if request.method == 'POST':
        username = request.POST.get('username')
        request.session['username'] = username

        # 파이썬 모든 타입 저장가능
        request.session['point'] = 1234567890
        request.session['prob'] = 12345.67890
        request.session['expired'] = True
        request.session['nums'] = [1, 2, 3, 4, 5]
        request.session['data'] = {
            'message': '안녕~ 세션 🎱🎱🎱',
            'today': datetime.now().strftime('%Y-%m-%d'),
        }

        return redirect('app:index')
    return redirect('app:index')

def clear_session(request):
    # 세션 특정 데이터 삭제
    try:
        del request.session['username']
    except KeyError:
        pass

    # 세션 전체 데이터 삭제
    request.session.flush()
    return redirect('app:index')