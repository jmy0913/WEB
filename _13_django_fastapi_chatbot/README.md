# ChatBot Application with Django + FastAPI + LangChain

This project consists of two interconnected applications:

## Project Structure

```
04_django_fastapi_langchain/
├── django_webapp/          # Django Web Application (Frontend)
├── fastapi_langchain/      # FastAPI + LangChain Service (Backend API)
└── README.md
```

## 1. Django Web App (`django_webapp/`)
- **Purpose**: Provides user interface for the chatbot
- **Port**: 8000
- **Features**:
  - Modern chat interface
  - Message history display (one message per database row)
  - Real-time communication with FastAPI service
  - Admin interface for message management

## 2. FastAPI LangChain App (`fastapi_langchain/`)
- **Purpose**: Handles chat logic and OpenAI communication
- **Port**: 8001
- **Features**:
  - LangChain integration
  - OpenAI API communication
  - RESTful API endpoints

## Setup Instructions

### Prerequisites
```bash
pip install django fastapi uvicorn langchain openai python-dotenv requests
```

### Environment Setup
Create `.env` file in `fastapi_langchain/` directory:
```
OPENAI_API_KEY=your_openai_api_key_here
```

### Running the Applications

1. **Start FastAPI Service** (Terminal 1):
```bash
cd fastapi_langchain
uvicorn main:app --reload --port 8001
```

2. **Start Django Web App** (Terminal 2):
```bash
cd django_webapp
python manage.py makemigrations chat
python manage.py migrate
python manage.py runserver 8000
```

3. **Access the Application**:
   - Web Interface: http://localhost:8000
   - FastAPI Docs: http://localhost:8001/docs

## Database Structure
- **ChatMessage Model**: Each message (human or AI) is stored as a separate row
- **Fields**:
  - `session_id`: Session identifier for grouping conversations
  - `message_type`: 'human' or 'ai' to distinguish message sender
  - `content`: The actual message content
  - `created_at`: Timestamp of when the message was created

## API Communication
- Django webapp sends POST requests to FastAPI service
- FastAPI service processes requests using LangChain + OpenAI
- Both user messages and AI responses are saved separately to database
- Responses are returned to Django for display 