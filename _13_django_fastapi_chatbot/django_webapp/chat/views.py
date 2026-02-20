import json
import requests
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from .models import ChatMessage


def chat_view(request):
    """Main chat interface view"""
    session_id = request.GET.get('session_id')
    
    context = {}
    if session_id:
        context = {'session_id': session_id}
    return render(request, 'chat/chat.html', context)


@csrf_exempt
def send_message(request):
    """Send message to FastAPI service and return response"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_message = data.get('message', '')
            session_id = data.get('session_id', 'default')
            
            if not user_message:
                return JsonResponse({'error': 'Message is required'}, status=400)
            
            # Send request to FastAPI service
            fastapi_url = f"{settings.FASTAPI_SERVICE_URL}/chat/"
            payload = {
                'message': user_message,
                'session_id': session_id
            }
            
            response = requests.post(fastapi_url, json=payload, timeout=30)
            
            if response.status_code == 200:
                bot_response = response.json().get('response', '')
                
                # Save user message to database
                ChatMessage.objects.create(
                    session_id=session_id,
                    message_type='human',
                    content=user_message
                )
                
                # Save AI response to database
                ChatMessage.objects.create(
                    session_id=session_id,
                    message_type='ai',
                    content=bot_response
                )
                
                return JsonResponse({
                    'response': bot_response,
                    'status': 'success'
                })
            else:
                return JsonResponse({
                    'error': 'FastAPI service error',
                    'status': 'error'
                }, status=500)
                
        except requests.exceptions.RequestException as e:
            return JsonResponse({
                'error': f'Connection error: {str(e)}',
                'status': 'error'
            }, status=500)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
        except Exception as e:
            return JsonResponse({
                'error': f'Internal error: {str(e)}',
                'status': 'error'
            }, status=500)
    
    return JsonResponse({'error': 'Only POST method allowed'}, status=405)


def get_history(request):
    """Get chat history for a session"""
    session_id = request.GET.get('session_id', 'default')
    messages = ChatMessage.objects.filter(session_id=session_id)[:20]  # Last 20 messages
    
    history = []
    service_history = []
    for msg in messages:
        message_type = 'user' if msg.message_type == 'human' else 'bot'
        history.append({
            'type': message_type,
            'message': msg.content,
            'timestamp': msg.created_at.isoformat()
        })
        # Build history for FastAPI service using LangChain-friendly types
        service_history.append({
            'type': 'human' if msg.message_type == 'human' else 'ai',
            'content': msg.content
        })
    
    # Push history into FastAPI LangChain session so conversation can continue
    try:
        set_url = f"{settings.FASTAPI_SERVICE_URL}/chat/history/set"
        set_payload = {
            'session_id': session_id,
            'history': service_history
        }
        # Even if this fails, we still return the DB history to the client
        requests.post(set_url, json=set_payload, timeout=15)
    except requests.exceptions.RequestException:
        pass
    
    return JsonResponse({'history': history}) 