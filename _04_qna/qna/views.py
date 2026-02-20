from django.shortcuts import render, redirect, resolve_url
from .models import Question, Answer, QuestionForm
from django.http import Http404, HttpResponseForbidden, JsonResponse
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.contrib import messages

# View function 
# 1. url요청에 따른 template페이지 연결
# 2. template페이지에서 사용할 context객체 준비: DB 조회

# N + 1 이슈 (ORM):
# - 하나의 쿼리로 N개 레코드를 조회한 후, 각 객체에 대해서 추가로 1개의 쿼리를 추가실행하는 문제
# - select_related(): FK, OneToOne관계
# - prefetch_related(): ManyToMany, FK 역참조관계
def index(request):
    # page입력값
    page = request.GET.get('page', 1) # 기본값1

    # Question 목록 조회
    # questions = Question.objects.all().order_by('-created_at') # N+1이슈
    questions = Question.objects.prefetch_related('answers', 'author').order_by('-created_at')

    paginator = Paginator(questions, 10) # 한페이지당 게시물수
    page_obj = paginator.get_page(page) # 현재 페이지객체 (내용, 메타정보 포함)

    return render(request, 'qna/question_list.html', {'page_obj': page_obj})


def question_detail(request, id):
    print(f'question_detail: {id}')
    try: 
      question = Question.objects.get(id=id)
    except Question.DoesNotExist:
      raise Http404(f'해당 질문이 존재하지 않습니다😭: {id}')
    return render(request, 'qna/question_detail.html', {'question': question})

@login_required(login_url='uauth:login')
def answer_create(request, question_id):
  print(f'answer_create: {question_id=}')
  content = request.POST.get('content')
  print(f'{content=}')
  
  # 1.한건의 question 조회
  question = Question.objects.get(id=question_id)
  # 2.quesiton/content를 인자로 Answer객체 생성/저장
  answer = Answer.objects.create(question=question, content=content, author=request.user)
  print(f'#{question_id}번 질문에 대한 답변({answer.id})가 등록되었습니다.')

  # return redirect('qna:question_detail', id=question_id) # /qna/question/10
  return redirect(f'{resolve_url("qna:question_detail", id=question_id)}#answer_{answer.id}') # /qna/question/10#answer_123

@login_required(login_url='uauth:login')
def answer_delete(request, id):
    # question_id query parameter 가져오기
    question_id = request.GET.get('question_id')
    print(f'answer_id: {id}, question_id: {question_id}')

    # 답변 삭제 
    answer = Answer.objects.get(id=id)

    # 권한 검사 
    if request.user != answer.author:
      raise HttpResponseForbidden('해당 답변에 대한 삭제권한이 없습니다.')

    answer_deleted = answer.delete()
    print(f'answer_deleted: {answer_deleted}')

    return redirect('qna:question_detail', id=question_id)


@login_required(login_url='uauth:login')
def question_create(request):
    """
    GET: 질문 등록 폼페이지 응답
    POST: 사용자가 입력한 값(subject, content)을 가지고 실제 DB저장 처리(redirection)
    """
    print(f'{request.method=}')

    if request.method == 'POST':
      # POST방식 요청
      form = QuestionForm(request.POST)
      if form.is_valid():
        # question = form.save(commit=True) # 모델변환 및 DB저장
        question = form.save(commit=False) # 모델변환만 수행
        question.author = request.user # 현재 인증된 사용자 request.user
        question.save()

        print(f'질문{question.id}번이 등록되었습니다.')
        print(f'{question.subject=}')
        print(f'{question.author=}')
        print(f'{question.content=}')

        return redirect('qna:question_detail', id=question.id)
      else:
        # 사용자 입력값이 유효하지 않은 경우
        print(f'{form.errors=}')        
    else: 
      # GET방식 요청
      form = QuestionForm()
    
    context = {'form': form}
    return render(request, 'qna/question_form.html', context)

import json

@login_required(login_url='uauth:login')
def question_vote(request, id):
    # json body 내용 가져오기
    data = json.loads(request.body.decode('utf-8'))
    print(f'{data=}')

    # question 조회
    question = Question.objects.get(id=id)
    print(f'{question=}')
    
    # 현재 인증된 사용자의 추천유무
    # - question.voters.add(user)
    # - question.voters.remove(user)
    if question.voters.filter(id=request.user.id).exists():
      question.voters.remove(request.user)
    else: 
      question.voters.add(request.user) 
    
    return JsonResponse({
      'result': 'success',
      'question_id': question.id,
      'vote_count': question.voters.count(),
    })

@login_required(login_url='uauth:login')
def answer_vote(request, id):
  # answer 조회
    answer = Answer.objects.get(id=id)
    print(f'{answer=}')
    
    # 현재 인증된 사용자의 추천유무
    # - answer.voters.add(user)
    # - answer.voters.remove(user)
    if answer.voters.filter(id=request.user.id).exists():
      answer.voters.remove(request.user)
    else: 
      answer.voters.add(request.user) 
    
    return JsonResponse({
      'result': 'success',
      'answer_id': answer.id,
      'vote_count': answer.voters.count(),
    })

def question_search(request):
    query = request.GET.get('query')
    questions = Question.objects.filter(Q(subject__icontains=query) | Q(content__icontains=query)).order_by('-created_at') # 제목, 내용 검색  
    print(questions)
    # api가 요구하는 형식 (id, text를 포함)
    results = [{'id': question.id, 'text': question.subject} for question in questions]
    return JsonResponse({"results": results})

@login_required(login_url='uauth:login')
def question_modify(request, question_id):
    question = Question.objects.get(id=question_id)
    # 수정권한 확인
    if request.user != question.author and not request.user.is_staff:
        messages.error(request, '수정권한이 없습니다') 
        return redirect('qna:question_detail', id=question.id)

    if request.method == "POST":
        form = QuestionForm(request.POST, instance=question) # 기존 question 객체에 사용자 입력값을 덮어씌운다.
        if form.is_valid():
            question = form.save(commit=True)
            messages.success(request, '정상적으로 수정되었습니다.') 
            return redirect('qna:question_detail', id=question.id)
    else:
        form = QuestionForm(instance=question)
        
    context = {'form': form}
    return render(request, 'qna/question_form.html', context)


@login_required(login_url='uauth:login')
def question_delete(request, question_id):
    question = Question.objects.get(id=question_id)
    # 삭제권한 확인
    if request.user != question.author and not request.user.is_staff:
        messages.error(request, '삭제권한이 없습니다')
        return redirect('qna:question_detail', question_id=question.id)
    question.delete()
    messages.success(request, '정상적으로 삭제되었습니다.') 
    return redirect('qna:index')

@login_required(login_url='uauth:login')
def answer_modify(request, answer_id):
    question_id = request.GET.get('question_id')
    answer = Answer.objects.get(id=answer_id)
    # 인가 처리
    if request.user != answer.author:
        messages.error(request, '수정권한이 없습니다.')
        return redirect('qna:question_detail', id=question_id)

    if request.method == 'POST':
        new_content = request.POST['content']
        answer.content = new_content
        answer.save()
        messages.success(request, '정상적으로 수정되었습니다.')

    return redirect(f'{resolve_url('qna:question_detail', id=question_id)}#answer_{answer.id}')

