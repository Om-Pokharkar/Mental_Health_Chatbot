from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
import torch
import numpy as np
from typing import Dict, List, Tuple
import logging

class BERTService:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        
        # Initialize BERT models
        self.sentiment_analyzer = None
        self.mental_health_classifier = None
        self.crisis_detector = None
        
        self._load_models()
    
    def _load_models(self):
        """Load pre-trained BERT models for different tasks"""
        try:
            # Sentiment analysis pipeline
            self.sentiment_analyzer = pipeline(
                "sentiment-analysis",
                model="cardiffnlp/twitter-roberta-base-sentiment-latest",
                device=0 if self.device == "cuda" else -1
            )
            
            # Mental health classification (using a general classifier for now)
            # In production, you'd use a fine-tuned model on mental health data
            self.mental_health_classifier = pipeline(
                "text-classification",
                model="distilbert-base-uncased",
                device=0 if self.device == "cuda" else -1
            )
            
            self.logger.info("BERT models loaded successfully")
            
        except Exception as e:
            self.logger.error(f"Error loading BERT models: {e}")
            # Fallback to basic sentiment analysis
            self._load_fallback_models()
    
    def _load_fallback_models(self):
        """Load basic models as fallback"""
        try:
            self.sentiment_analyzer = pipeline(
                "sentiment-analysis",
                model="distilbert-base-uncased-finetuned-sst-2-english",
                device=0 if self.device == "cuda" else -1
            )
            self.logger.info("Fallback models loaded")
        except Exception as e:
            self.logger.error(f"Error loading fallback models: {e}")
    
    def analyze_sentiment(self, text: str) -> Dict:
        """Analyze sentiment of the given text"""
        try:
            if not self.sentiment_analyzer:
                return self._basic_sentiment_analysis(text)
            
            result = self.sentiment_analyzer(text)[0]
            
            # Map sentiment labels to our format
            sentiment_mapping = {
                'positive': 'positive',
                'negative': 'negative',
                'neutral': 'neutral',
                'LABEL_0': 'negative',
                'LABEL_1': 'positive',
                'LABEL_2': 'neutral'
            }
            
            sentiment = sentiment_mapping.get(result['label'], 'neutral')
            confidence = result['score']
            
            return {
                'sentiment': sentiment,
                'confidence': confidence,
                'text': text
            }
            
        except Exception as e:
            self.logger.error(f"Error in sentiment analysis: {e}")
            return self._basic_sentiment_analysis(text)
    
    def detect_mental_health_indicators(self, text: str) -> Dict:
        """Detect mental health indicators in the text"""
        try:
            # Keywords for different mental health conditions
            depression_keywords = [
                'sad', 'depressed', 'hopeless', 'worthless', 'empty', 'tired',
                'sleep', 'appetite', 'concentration', 'suicide', 'death', 'die',
                'kill myself', 'end it all', 'no point', 'better off dead'
            ]
            
            anxiety_keywords = [
                'anxious', 'worried', 'nervous', 'panic', 'fear', 'stress',
                'overwhelmed', 'can\'t breathe', 'heart racing', 'sweating',
                'restless', 'irritable', 'tension'
            ]
            
            stress_keywords = [
                'stressed', 'overwhelmed', 'pressure', 'burnout', 'exhausted',
                'tired', 'fatigue', 'headache', 'muscle tension'
            ]
            
            text_lower = text.lower()
            
            # Count keyword occurrences
            depression_score = sum(1 for keyword in depression_keywords if keyword in text_lower)
            anxiety_score = sum(1 for keyword in anxiety_keywords if keyword in text_lower)
            stress_score = sum(1 for keyword in stress_keywords if keyword in text_lower)
            
            # Normalize scores
            max_possible = len(depression_keywords)  # Use as reference
            depression_level = min(depression_score / 3, 1.0)  # Threshold of 3 keywords
            anxiety_level = min(anxiety_score / 3, 1.0)
            stress_level = min(stress_score / 3, 1.0)
            
            return {
                'depression_indicators': {
                    'level': depression_level,
                    'score': depression_score,
                    'keywords_found': [kw for kw in depression_keywords if kw in text_lower]
                },
                'anxiety_indicators': {
                    'level': anxiety_level,
                    'score': anxiety_score,
                    'keywords_found': [kw for kw in anxiety_keywords if kw in text_lower]
                },
                'stress_indicators': {
                    'level': stress_level,
                    'score': stress_score,
                    'keywords_found': [kw for kw in stress_keywords if kw in text_lower]
                }
            }
            
        except Exception as e:
            self.logger.error(f"Error in mental health detection: {e}")
            return {
                'depression_indicators': {'level': 0, 'score': 0, 'keywords_found': []},
                'anxiety_indicators': {'level': 0, 'score': 0, 'keywords_found': []},
                'stress_indicators': {'level': 0, 'score': 0, 'keywords_found': []}
            }
    
    def assess_crisis_risk(self, text: str, sentiment_result: Dict, mental_health_result: Dict) -> Dict:
        """Assess crisis risk level based on multiple factors"""
        try:
            risk_score = 0
            risk_factors = []
            
            # Sentiment-based risk
            if sentiment_result.get('sentiment') == 'negative':
                risk_score += 0.3
                risk_factors.append('negative_sentiment')
            
            # Mental health indicators
            depression_level = mental_health_result.get('depression_indicators', {}).get('level', 0)
            if depression_level > 0.5:
                risk_score += 0.4
                risk_factors.append('high_depression_indicators')
            
            # Crisis keywords
            crisis_keywords = [
                'suicide', 'kill myself', 'end it all', 'better off dead',
                'want to die', 'no reason to live', 'give up', 'hopeless'
            ]
            
            text_lower = text.lower()
            crisis_keywords_found = [kw for kw in crisis_keywords if kw in text_lower]
            
            if crisis_keywords_found:
                risk_score += 0.5
                risk_factors.append('crisis_keywords')
            
            # Determine risk level
            if risk_score >= 0.8:
                risk_level = 'high'
                action_required = 'immediate_intervention'
            elif risk_score >= 0.5:
                risk_level = 'medium'
                action_required = 'monitor_closely'
            elif risk_score >= 0.2:
                risk_level = 'low'
                action_required = 'continue_support'
            else:
                risk_level = 'minimal'
                action_required = 'normal_conversation'
            
            return {
                'risk_level': risk_level,
                'risk_score': risk_score,
                'risk_factors': risk_factors,
                'crisis_keywords_found': crisis_keywords_found,
                'action_required': action_required,
                'recommendation': self._get_crisis_recommendation(risk_level)
            }
            
        except Exception as e:
            self.logger.error(f"Error in crisis assessment: {e}")
            return {
                'risk_level': 'unknown',
                'risk_score': 0,
                'risk_factors': [],
                'crisis_keywords_found': [],
                'action_required': 'normal_conversation',
                'recommendation': 'Continue normal conversation'
            }
    
    def _get_crisis_recommendation(self, risk_level: str) -> str:
        """Get recommendation based on risk level"""
        recommendations = {
            'high': 'Immediate crisis intervention required. Provide emergency helpline numbers and encourage professional help.',
            'medium': 'Monitor conversation closely. Provide supportive responses and suggest professional consultation.',
            'low': 'Continue supportive conversation. Offer resources for mental health support.',
            'minimal': 'Continue normal conversation with supportive responses.'
        }
        return recommendations.get(risk_level, 'Continue normal conversation')
    
    def _basic_sentiment_analysis(self, text: str) -> Dict:
        """Basic sentiment analysis as fallback"""
        positive_words = ['good', 'great', 'happy', 'joy', 'love', 'hope', 'better', 'positive']
        negative_words = ['bad', 'sad', 'angry', 'hate', 'terrible', 'awful', 'depressed', 'suicide']
        
        text_lower = text.lower()
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)
        
        if positive_count > negative_count:
            sentiment = 'positive'
            confidence = 0.6
        elif negative_count > positive_count:
            sentiment = 'negative'
            confidence = 0.6
        else:
            sentiment = 'neutral'
            confidence = 0.5
        
        return {
            'sentiment': sentiment,
            'confidence': confidence,
            'text': text
        }
    
    def analyze_conversation(self, messages: List[Dict]) -> Dict:
        """Analyze entire conversation for patterns"""
        try:
            if not messages:
                return {'error': 'No messages to analyze'}
            
            # Analyze each message
            analyses = []
            for message in messages:
                if message.get('is_user', True):  # Only analyze user messages
                    text = message.get('text', '')
                    sentiment = self.analyze_sentiment(text)
                    mental_health = self.detect_mental_health_indicators(text)
                    crisis_risk = self.assess_crisis_risk(text, sentiment, mental_health)
                    
                    analyses.append({
                        'message_id': message.get('id'),
                        'text': text,
                        'sentiment': sentiment,
                        'mental_health': mental_health,
                        'crisis_risk': crisis_risk
                    })
            
            # Overall conversation analysis
            if analyses:
                avg_sentiment_confidence = np.mean([a['sentiment']['confidence'] for a in analyses])
                max_risk_score = max([a['crisis_risk']['risk_score'] for a in analyses])
                total_risk_factors = set()
                for analysis in analyses:
                    total_risk_factors.update(analysis['crisis_risk']['risk_factors'])
                
                return {
                    'message_analyses': analyses,
                    'conversation_summary': {
                        'total_messages': len(analyses),
                        'average_sentiment_confidence': avg_sentiment_confidence,
                        'highest_risk_score': max_risk_score,
                        'total_risk_factors': list(total_risk_factors),
                        'overall_assessment': self._get_overall_assessment(max_risk_score, avg_sentiment_confidence)
                    }
                }
            
            return {'error': 'No user messages found'}
            
        except Exception as e:
            self.logger.error(f"Error in conversation analysis: {e}")
            return {'error': f'Analysis failed: {str(e)}'}
    
    def _get_overall_assessment(self, max_risk_score: float, avg_confidence: float) -> str:
        """Get overall assessment of the conversation"""
        if max_risk_score >= 0.8:
            return 'High risk conversation - immediate attention required'
        elif max_risk_score >= 0.5:
            return 'Moderate risk - monitor closely'
        elif max_risk_score >= 0.2:
            return 'Low risk - continue supportive conversation'
        else:
            return 'Normal conversation - continue as usual'

# Global instance
bert_service = BERTService() 