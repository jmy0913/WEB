from django.contrib.auth.models import User, Group
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST, require_http_methods
from webpush import send_user_notification, send_group_notification
from webpush.models import SubscriptionInfo, PushInformation, Group as WebpushGroup


@require_GET # GET 요청만 허용
def index(request):
    # 사용자 구독을 group단위로 관리하려면, context객체에  webpush=그룹명 추가
    # button#webpush-subscribe-button[data-group=그룹명]로 처리된다.
    webpush = {"group": "my_group" }
    # webpush = {}
    return render(request, 'app/index.html', {"webpush": webpush})


def user_webpush(request):
    """
    특정 사용자에게 웹 푸시 알림을 보내는 뷰
    :param request:
    :return:
    """
    try:
        payload = {
            "head": "Hello",
            "body": "World!",
            "icon": "https://d.pr/i/KSRgJS+", # 아이콘
            "url": "https://www.example.com" # 알림 클릭시 이동할 url
        }
        user_id = 1
        user = User.objects.get(id=user_id) # 푸쉬알림을 받을 사용자 (구독한 경우만 푸쉬알림 전송)
        send_user_notification(user=user, payload=payload, ttl=1000)
        return JsonResponse(status=200, data={"message": "Web push successful"})
    except TypeError:
        return JsonResponse(status=500, data={"message": "An error occurred"})

def group_webpush(request):
    """
    특정 사용자에게 웹 푸시 알림을 보내는 뷰
    :param request:
    :return:
    """
    try:
        payload = {
            "head": "Hello-Group",
            "body": "World!-Group",
            "icon": "https://d.pr/i/KSRgJS+", # 아이콘
        }
        group, created = Group.objects.get_or_create(name='my_group')
        send_group_notification(group_name="my_group", payload=payload, ttl=1000)
        return JsonResponse(status=200, data={"message": "Web push successful"})
    except TypeError:
        return JsonResponse(status=500, data={"message": "An error occurred"})


def custom_group_create(request):
    django_group, created = Group.objects.get_or_create(name='custom_group')
    user1 = User.objects.get(id=1)
    user2 = User.objects.get(id=2)
    django_group.user_set.add(user1, user2)
    return JsonResponse(status=200, data={"message": "User added to Group successfully!"})


def custom_group_webpush(request):
    """
    특정 사용자에게 웹 푸시 알림을 보내는 뷰
    :param request:
    :return:
    """
    try:
        payload = {
            "head": "Hello-Custom-Group",
            "body": "World!-Custom-Group",
            "icon": "https://d.pr/i/KSRgJS+", # 아이콘
        }
        django_group, created = Group.objects.get_or_create(name='custom_group')
        users = django_group.user_set.all()
        for user in users:
            send_user_notification(user=user, payload=payload, ttl=1000)
        return JsonResponse(status=200, data={"message": "Web push successful"})
    except TypeError:
        return JsonResponse(status=500, data={"message": "An error occurred"})
