from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Dict, Optional
from datetime import datetime
import uuid
from app.services.bert_service import bert_service
from app.services.chat_service import ChatService

router = APIRouter()
chat_service = ChatService()

class MessageRequest(BaseModel):
    text: str
    user_id: Optional[str] = None
    conversation_id: Optional[str] = None

class MessageResponse(BaseModel):
    id: str
    text: str
    is_user: bool
    timestamp: str
    sentiment_analysis: Optional[Dict] = None
    mental_health_indicators: Optional[Dict] = None
    crisis_risk: Optional[Dict] = None

class ConversationRequest(BaseModel):
    user_id: str
    title: Optional[str] = None

class ConversationResponse(BaseModel):
    id: str
    title: str
    user_id: str
    created_at: str
    message_count: int
    last_message: Optional[str] = None

@router.post("/send-message", response_model=MessageResponse)
async def send_message(request: MessageRequest):
    """Send a message and get AI response with BERT analysis"""
    try:
        # Generate user message ID
        user_message_id = str(uuid.uuid4())
        user_message = {
            "id": user_message_id,
            "text": request.text,
            "is_user": True,
            "timestamp": datetime.now().isoformat()
        }
        
        # Analyze user message with BERT
        sentiment_analysis = bert_service.analyze_sentiment(request.text)
        mental_health_indicators = bert_service.detect_mental_health_indicators(request.text)
        crisis_risk = bert_service.assess_crisis_risk(
            request.text, 
            sentiment_analysis, 
            mental_health_indicators
        )
        
        # Generate AI response based on analysis
        ai_response = chat_service.generate_response(
            request.text, 
            sentiment_analysis, 
            mental_health_indicators, 
            crisis_risk
        )
        
        # Generate AI message ID
        ai_message_id = str(uuid.uuid4())
        ai_message = {
            "id": ai_message_id,
            "text": ai_response,
            "is_user": False,
            "timestamp": datetime.now().isoformat()
        }
        
        # Save messages to conversation
        if request.conversation_id:
            chat_service.add_message_to_conversation(
                request.conversation_id, 
                user_message
            )
            chat_service.add_message_to_conversation(
                request.conversation_id, 
                ai_message
            )
        
        return MessageResponse(
            id=ai_message_id,
            text=ai_response,
            is_user=False,
            timestamp=ai_message["timestamp"],
            sentiment_analysis=sentiment_analysis,
            mental_health_indicators=mental_health_indicators,
            crisis_risk=crisis_risk
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing message: {str(e)}")

@router.post("/conversations", response_model=ConversationResponse)
async def create_conversation(request: ConversationRequest):
    """Create a new conversation"""
    try:
        conversation_id = chat_service.create_conversation(
            user_id=request.user_id,
            title=request.title or f"Conversation {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        )
        
        conversation = chat_service.get_conversation(conversation_id)
        
        return ConversationResponse(
            id=conversation["id"],
            title=conversation["title"],
            user_id=conversation["user_id"],
            created_at=conversation["created_at"],
            message_count=len(conversation.get("messages", [])),
            last_message=conversation.get("last_message")
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating conversation: {str(e)}")

@router.get("/conversations/{user_id}", response_model=List[ConversationResponse])
async def get_user_conversations(user_id: str):
    """Get all conversations for a user"""
    try:
        conversations = chat_service.get_user_conversations(user_id)
        
        return [
            ConversationResponse(
                id=conv["id"],
                title=conv["title"],
                user_id=conv["user_id"],
                created_at=conv["created_at"],
                message_count=len(conv.get("messages", [])),
                last_message=conv.get("last_message")
            )
            for conv in conversations
        ]
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching conversations: {str(e)}")

@router.get("/conversations/{conversation_id}/messages", response_model=List[MessageResponse])
async def get_conversation_messages(conversation_id: str):
    """Get all messages in a conversation"""
    try:
        conversation = chat_service.get_conversation(conversation_id)
        if not conversation:
            raise HTTPException(status_code=404, detail="Conversation not found")
        
        messages = conversation.get("messages", [])
        
        return [
            MessageResponse(
                id=msg["id"],
                text=msg["text"],
                is_user=msg["is_user"],
                timestamp=msg["timestamp"]
            )
            for msg in messages
        ]
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching messages: {str(e)}")

@router.delete("/conversations/{conversation_id}")
async def delete_conversation(conversation_id: str):
    """Delete a conversation"""
    try:
        success = chat_service.delete_conversation(conversation_id)
        if not success:
            raise HTTPException(status_code=404, detail="Conversation not found")
        
        return {"message": "Conversation deleted successfully"}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting conversation: {str(e)}")

@router.post("/conversations/{conversation_id}/analyze")
async def analyze_conversation(conversation_id: str):
    """Analyze entire conversation with BERT"""
    try:
        conversation = chat_service.get_conversation(conversation_id)
        if not conversation:
            raise HTTPException(status_code=404, detail="Conversation not found")
        
        messages = conversation.get("messages", [])
        
        # Analyze conversation with BERT
        analysis_result = bert_service.analyze_conversation(messages)
        
        return {
            "conversation_id": conversation_id,
            "analysis": analysis_result,
            "analyzed_at": datetime.now().isoformat()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing conversation: {str(e)}") 