import os
from typing import Dict, List, Optional, Callable
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.messages import BaseMessage
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
import logging

# Load environment variables
load_dotenv()

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class LangChainChatService:
    """LangChain service for handling chat interactions with OpenAI using RunnableWithMessageHistory"""
    
    def __init__(self):
        """Initialize the service with OpenAI configuration"""
        self.api_key = os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY environment variable is required")
        
        self.model_name = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.temperature = float(os.getenv("OPENAI_TEMPERATURE", "0.7"))
        self.max_tokens = int(os.getenv("OPENAI_MAX_TOKENS", "1000"))
        
        # Initialize OpenAI chat model
        self.llm = ChatOpenAI(
            openai_api_key=self.api_key,
            model=self.model_name,
            temperature=self.temperature,
            max_tokens=self.max_tokens
        )
        
        # Create prompt template with message history placeholder
        self.prompt = ChatPromptTemplate.from_messages([
            (
                "system", 
                "You are a helpful AI assistant. You provide clear, accurate, and helpful responses. "
                "You can communicate in Korean or English based on the user's preference. "
                "Be conversational and friendly."
            ),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{input}")
        ])
        
        # Create the chain
        self.chain = self.prompt | self.llm
        
        # Store chat message histories for different sessions
        self.session_stores: Dict[str, ChatMessageHistory] = {}
        
        # Create runnable with message history
        self.runnable_with_history = RunnableWithMessageHistory(
            self.chain,
            self.get_session_history,
            input_messages_key="input",
            history_messages_key="history",
        )
        
        logger.info(f"LangChain service initialized with model: {self.model_name}")
    
    def get_session_history(self, session_id: str) -> BaseChatMessageHistory:
        """Get or create chat message history for a session"""
        if session_id not in self.session_stores:
            self.session_stores[session_id] = ChatMessageHistory()
            logger.info(f"Created new chat history for session: {session_id}")
        
        return self.session_stores[session_id]
    
    async def get_chat_response(self, message: str, session_id: str = "default") -> str:
        """Get chat response from OpenAI using RunnableWithMessageHistory"""
        try:
            logger.info(f"Sending message to OpenAI for session {session_id}: {message[:50]}...")
            
            # Use RunnableWithMessageHistory to get response with automatic history management
            response = await self.runnable_with_history.ainvoke(
                {"input": message},
                config={"configurable": {"session_id": session_id}}
            )
            
            bot_response = response.content
            logger.info(f"Received response for session {session_id}: {bot_response[:50]}...")
            
            return bot_response
            
        except Exception as e:
            logger.error(f"Error getting chat response: {str(e)}")
            raise Exception(f"Failed to get response from AI: {str(e)}")
    
    def clear_session_memory(self, session_id: str) -> bool:
        """Clear conversation memory for a specific session"""
        if session_id in self.session_stores:
            del self.session_stores[session_id]
            logger.info(f"Cleared chat history for session: {session_id}")
            return True
        return False
    
    def get_chat_history_for_display(self, session_id: str) -> List[Dict]:
        """Get conversation history for a session in display format"""
        if session_id not in self.session_stores:
            return []
        
        chat_history = self.session_stores[session_id]
        messages = chat_history.messages
        
        history = []
        for msg in messages:
            if hasattr(msg, 'type'):
                if msg.type == "human":
                    history.append({"type": "user", "content": msg.content})
                elif msg.type == "ai":
                    history.append({"type": "assistant", "content": msg.content})
        
        return history
    
    def get_active_sessions(self) -> List[str]:
        """Get list of active session IDs"""
        return list(self.session_stores.keys())

    def set_history(self, session_id: str, items: List[Dict[str, str]]) -> int:
        """Replace a session's history with provided items.
        Items accept types: 'human'|'user' and 'ai'|'assistant'. Returns number of messages loaded."""
        # Reset history
        self.session_stores[session_id] = ChatMessageHistory()
        loaded = 0
        for item in items:
            try:
                message_type = (item.get("type") or "").lower()
                content = item.get("content") or ""
                if not content:
                    continue
                if message_type in ("human", "user"):
                    self.session_stores[session_id].add_user_message(content)
                    loaded += 1
                elif message_type in ("ai", "assistant"):
                    self.session_stores[session_id].add_ai_message(content)
                    loaded += 1
            except Exception as e:
                logger.warning(f"Skipping invalid history item for session {session_id}: {e}")
        logger.info(f"Loaded {loaded} history messages into session {session_id}")
        return loaded
# Create global service instance
chat_service = LangChainChatService() 