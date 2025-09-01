from typing import Dict, List, Optional
from datetime import datetime
import uuid
import json
import os
from pathlib import Path

class ChatService:
    def __init__(self):
        self.data_dir = Path("data/conversations")
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        # In-memory storage for development (replace with database in production)
        self.conversations = {}
        self.user_conversations = {}
        
        # Load existing conversations
        self._load_conversations()
    
    def _load_conversations(self):
        """Load conversations from disk"""
        try:
            for file_path in self.data_dir.glob("*.json"):
                with open(file_path, 'r') as f:
                    conversation = json.load(f)
                    conv_id = conversation['id']
                    self.conversations[conv_id] = conversation
                    
                    user_id = conversation['user_id']
                    if user_id not in self.user_conversations:
                        self.user_conversations[user_id] = []
                    self.user_conversations[user_id].append(conv_id)
        except Exception as e:
            print(f"Error loading conversations: {e}")
    
    def _save_conversation(self, conversation_id: str):
        """Save conversation to disk"""
        try:
            if conversation_id in self.conversations:
                file_path = self.data_dir / f"{conversation_id}.json"
                with open(file_path, 'w') as f:
                    json.dump(self.conversations[conversation_id], f, indent=2)
        except Exception as e:
            print(f"Error saving conversation: {e}")
    
    def create_conversation(self, user_id: str, title: str) -> str:
        """Create a new conversation"""
        conversation_id = str(uuid.uuid4())
        conversation = {
            "id": conversation_id,
            "user_id": user_id,
            "title": title,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
            "messages": [],
            "last_message": None
        }
        
        self.conversations[conversation_id] = conversation
        
        if user_id not in self.user_conversations:
            self.user_conversations[user_id] = []
        self.user_conversations[user_id].append(conversation_id)
        
        self._save_conversation(conversation_id)
        return conversation_id
    
    def get_conversation(self, conversation_id: str) -> Optional[Dict]:
        """Get a conversation by ID"""
        return self.conversations.get(conversation_id)
    
    def get_user_conversations(self, user_id: str) -> List[Dict]:
        """Get all conversations for a user"""
        conversation_ids = self.user_conversations.get(user_id, [])
        conversations = []
        
        for conv_id in conversation_ids:
            if conv_id in self.conversations:
                conversations.append(self.conversations[conv_id])
        
        # Sort by updated_at (most recent first)
        conversations.sort(key=lambda x: x['updated_at'], reverse=True)
        return conversations
    
    def add_message_to_conversation(self, conversation_id: str, message: Dict):
        """Add a message to a conversation"""
        if conversation_id in self.conversations:
            self.conversations[conversation_id]['messages'].append(message)
            self.conversations[conversation_id]['updated_at'] = datetime.now().isoformat()
            self.conversations[conversation_id]['last_message'] = message['text']
            self._save_conversation(conversation_id)
    
    def delete_conversation(self, conversation_id: str) -> bool:
        """Delete a conversation"""
        if conversation_id in self.conversations:
            conversation = self.conversations[conversation_id]
            user_id = conversation['user_id']
            
            # Remove from user's conversations
            if user_id in self.user_conversations:
                self.user_conversations[user_id] = [
                    conv_id for conv_id in self.user_conversations[user_id] 
                    if conv_id != conversation_id
                ]
            
            # Remove from conversations
            del self.conversations[conversation_id]
            
            # Delete file
            file_path = self.data_dir / f"{conversation_id}.json"
            if file_path.exists():
                file_path.unlink()
            
            return True
        return False
    
    def generate_response(self, user_message: str, sentiment_analysis: Dict, 
                         mental_health_indicators: Dict, crisis_risk: Dict) -> str:
        """Generate AI response based on BERT analysis"""
        
        # Crisis detection - immediate intervention
        if crisis_risk.get('risk_level') == 'high':
            return self._generate_crisis_response(crisis_risk)
        
        # Mental health indicators
        depression_level = mental_health_indicators.get('depression_indicators', {}).get('level', 0)
        anxiety_level = mental_health_indicators.get('anxiety_indicators', {}).get('level', 0)
        stress_level = mental_health_indicators.get('stress_indicators', {}).get('level', 0)
        
        sentiment = sentiment_analysis.get('sentiment', 'neutral')
        
        # Generate appropriate response based on analysis
        if depression_level > 0.6:
            return self._generate_depression_response(user_message, depression_level)
        elif anxiety_level > 0.6:
            return self._generate_anxiety_response(user_message, anxiety_level)
        elif stress_level > 0.6:
            return self._generate_stress_response(user_message, stress_level)
        elif sentiment == 'negative':
            return self._generate_supportive_response(user_message, sentiment_analysis)
        else:
            return self._generate_general_response(user_message, sentiment_analysis)
    
    def _generate_crisis_response(self, crisis_risk: Dict) -> str:
        """Generate response for crisis situations"""
        risk_factors = crisis_risk.get('risk_factors', [])
        
        response = "I'm very concerned about what you're sharing. "
        
        if 'crisis_keywords' in risk_factors:
            response += "If you're having thoughts of harming yourself, please know that help is available right now. "
        
        response += "I strongly encourage you to reach out for immediate support:\n\n"
        response += "📞 Call 14416 - Mental Health Helpline India (24/7)\n"
        response += "💬 Text HOME to 14416 for crisis support\n"
        response += "🚨 If you're in immediate danger, call 112\n\n"
        response += "You don't have to go through this alone. Professional help is available and can make a real difference."
        
        return response
    
    def _generate_depression_response(self, user_message: str, depression_level: float) -> str:
        """Generate response for depression indicators"""
        responses = [
            "I can hear that you're going through a really difficult time, and I want you to know that your feelings are valid. Depression can make everything feel overwhelming and hopeless, but these feelings don't define your worth or your future.",
            
            "It sounds like you're experiencing some symptoms of depression. While I'm here to listen and support you, it's important to know that depression is a treatable condition. Speaking with a mental health professional can provide you with the tools and support you need.",
            
            "I'm sorry you're feeling this way. Depression can be incredibly isolating, but you're not alone in this struggle. Many people have found relief through professional help, and there are effective treatments available."
        ]
        
        # Add personalized elements based on the message
        if 'tired' in user_message.lower() or 'sleep' in user_message.lower():
            response = "I notice you mentioned feeling tired or having trouble sleeping. These are common symptoms of depression that can really impact your daily life. "
        elif 'worthless' in user_message.lower() or 'hopeless' in user_message.lower():
            response = "I hear you expressing feelings of worthlessness or hopelessness. These thoughts are symptoms of depression, not truths about who you are. "
        else:
            response = "I can sense that you're struggling with some really difficult emotions. "
        
        response += "Would you like to talk more about what you're experiencing? I'm here to listen, and I can also help you find resources for professional support."
        
        return response
    
    def _generate_anxiety_response(self, user_message: str, anxiety_level: float) -> str:
        """Generate response for anxiety indicators"""
        responses = [
            "I can hear that you're feeling anxious and overwhelmed. Anxiety can make even everyday situations feel incredibly challenging. Your feelings are real and valid.",
            
            "It sounds like you're experiencing significant anxiety. While anxiety can feel overwhelming, there are effective strategies and treatments that can help you manage these feelings.",
            
            "I understand that anxiety can make everything feel uncertain and scary. You're not alone in feeling this way, and there are people who can help you develop coping strategies."
        ]
        
        if 'panic' in user_message.lower() or 'can\'t breathe' in user_message.lower():
            response = "I hear you describing what sounds like panic symptoms. These can be very frightening experiences. "
        elif 'worried' in user_message.lower() or 'nervous' in user_message.lower():
            response = "I can sense the worry and nervousness in your message. Anxiety can make us feel like we're constantly on edge. "
        else:
            response = "I can feel the anxiety in what you're sharing. "
        
        response += "Would you like to talk about what's causing these feelings? Sometimes just talking about our worries can help, and I can also suggest some techniques that might help you feel more grounded."
        
        return response
    
    def _generate_stress_response(self, user_message: str, stress_level: float) -> str:
        """Generate response for stress indicators"""
        response = "I can hear that you're under a lot of stress right now. Stress can really take a toll on both our mental and physical well-being. "
        
        if stress_level > 0.8:
            response += "It sounds like you're experiencing high levels of stress, which can be overwhelming. "
        else:
            response += "While some stress is normal, it's important to find healthy ways to manage it. "
        
        response += "Would you like to talk about what's causing this stress? Sometimes identifying the sources of stress can help us find ways to address them. I'm here to listen and support you."
        
        return response
    
    def _generate_supportive_response(self, user_message: str, sentiment_analysis: Dict) -> str:
        """Generate supportive response for negative sentiment"""
        responses = [
            "I'm sorry you're feeling this way. It sounds like you're going through a difficult time, and I want you to know that it's okay to not be okay.",
            
            "I can hear the pain in your words, and I want you to know that your feelings matter. You don't have to go through this alone.",
            
            "Thank you for sharing this with me. It takes courage to open up about difficult feelings, and I'm here to listen and support you."
        ]
        
        import random
        response = random.choice(responses)
        response += " Would you like to tell me more about what's going on? I'm here to listen."
        
        return response
    
    def _generate_general_response(self, user_message: str, sentiment_analysis: Dict) -> str:
        """Generate general response for neutral/positive sentiment"""
        responses = [
            "Thank you for sharing that with me. I'm here to listen and support you through whatever you're going through.",
            
            "I appreciate you opening up to me. How are you feeling about this situation?",
            
            "I'm here to listen and support you. Is there anything specific you'd like to talk about or work through?"
        ]
        
        import random
        return random.choice(responses) 