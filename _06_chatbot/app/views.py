from django.shortcuts import render
from django.http import HttpResponseBadRequest, JsonResponse, HttpResponseNotFound, HttpResponse

from langchain_core.chat_history import BaseChatMessageHistory, InMemoryChatMessageHistory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv
import uuid
import json

from .models import ChatMessage

load_dotenv()

class DatabaseChatMessageHistory(BaseChatMessageHistory):
  """
  db기반 채팅 메세지 히스토리객체
  """
  def __init__(self, session_id):
    self.session_id = session_id

  @property # 메소드를 속성처럼 사용
  def messages(self):
    chat_messages = ChatMessage.objects.filter(session_id=self.session_id)
    # ChatMessage모델객체를 langchain Message객체로 변환
    messages = []
    for chat_message in chat_messages:
      if chat_message.message_type == 'human':
        messages.append(HumanMessage(content=chat_message.content))
      elif chat_message.message_type == 'ai':
        messages.append(AIMessage(content=chat_message.content))
    return messages

  def add_message(self, message: BaseMessage):
    if isinstance(message, AIMessage):
      message_type = 'ai'
    else: 
      message_type = 'human'

    ChatMessage.objects.create(
      session_id=self.session_id,
      message_type=message_type,
      content=message.content
    )

  def clear(self):
    ChatMessage.objects.filter(session_id=self.session_id).delete()
    

model = ChatOpenAI(model_name='gpt-4.1', temperature=0.3)

prompt = ChatPromptTemplate.from_messages([
  ('system', '''
너는 IT분야 최고의 직업상담사 챗봇이다. 
진로를 고민하는 취업준비생에게 현실적이면서, 용기를 줄수 있는 말투로 상담을 진행해야 한다.
'''),
  MessagesPlaceholder(variable_name='history'),
  ('human', '{query}')
])

chain = prompt | model


def get_by_session_id(session_id):
  return DatabaseChatMessageHistory(session_id)

chain_with_history = RunnableWithMessageHistory(
  chain,
  get_session_history=get_by_session_id,
  input_messages_key='query',
  history_messages_key='history'
)

def invoke(query, session_id):
  return chain_with_history.invoke(
    {'query': query},
    config={
      'configurable': {
        'session_id': session_id
      }
    }
  )


def index(request):
  session_id = request.GET.get('restore_sess_id')
  print(f'{session_id=}')

  chat_messages = None
  if session_id: 
    history = get_by_session_id(session_id)
    chat_messages = history.messages
    print(f'{chat_messages=}')

    # template에서 HumanMessage/AIMessage 분기처리를 위한 type속성 임의로 추가
    for message in chat_messages:
      if isinstance(message, HumanMessage):
        message.type = 'human'
      elif isinstance(message, AIMessage):
        message.type = 'ai'

  return render(request, 'app/index.html', {'chat_messages': chat_messages, 'session_id': session_id})




def init_chat(request):
  """
  채팅별 고유한 session_id를 발급하는 view함수
  """
  if request.method != 'POST':
    return HttpResponseBadRequest('POST Method Only!')

  session_id = str(uuid.uuid4())
  print(f'{session_id=}')
  return JsonResponse({'session_id': session_id}, status=201)


def chat(request):
  """
  채팅별 고유한 session_id와 함께 사용자 query에 응답하는 view함수
  """
  if request.method != 'POST':
    return HttpResponseBadRequest('POST Method Only!')
  
  # 사용자입력값 처리
  session_id = request.POST.get('session_id')
  query = request.POST.get('query')
  print(f'{session_id=}')
  print(f'{query=}')

  if not query:
    return HttpResponseBadRequest("query는 필수값입니다.")

  # AI 챗봇 질의
  response = invoke(query, session_id)
  print(f'{response=}')
  return JsonResponse({'content': response.content})

def del_chat(request):
  """
  채팅별 고유한 session_id를 입력으로 이전 대화내역을 삭제하는 view함수
  """
  if request.method != 'DELETE':
    return HttpResponseBadRequest('DELETE Method Only!')
  
  # http body에 작성된 json 데이터 가져오기(json문자열을 dict로 파싱)
  try: 
    body = json.loads(request.body)
    session_id = body.get('session_id')
    print(f'{session_id=}')
  except Exception:
    return HttpResponseBadRequest("Invalid JSON")
  
  history = get_by_session_id(session_id)
  history.clear()

  return HttpResponse(status=204)