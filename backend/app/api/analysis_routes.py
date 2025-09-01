from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, List, Optional
from datetime import datetime
from app.services.bert_service import bert_service

router = APIRouter()

class TextAnalysisRequest(BaseModel):
    text: str
    include_mental_health: bool = True
    include_crisis_assessment: bool = True

class TextAnalysisResponse(BaseModel):
    text: str
    sentiment_analysis: Dict
    mental_health_indicators: Optional[Dict] = None
    crisis_risk: Optional[Dict] = None
    analyzed_at: str

class BatchAnalysisRequest(BaseModel):
    texts: List[str]
    include_mental_health: bool = True
    include_crisis_assessment: bool = True

class BatchAnalysisResponse(BaseModel):
    analyses: List[Dict]
    summary: Dict
    analyzed_at: str

@router.post("/sentiment", response_model=TextAnalysisResponse)
async def analyze_sentiment(request: TextAnalysisRequest):
    """Analyze sentiment of a single text"""
    try:
        # Perform sentiment analysis
        sentiment_result = bert_service.analyze_sentiment(request.text)
        
        response_data = {
            "text": request.text,
            "sentiment_analysis": sentiment_result,
            "analyzed_at": datetime.now().isoformat()
        }
        
        # Add mental health indicators if requested
        if request.include_mental_health:
            mental_health_result = bert_service.detect_mental_health_indicators(request.text)
            response_data["mental_health_indicators"] = mental_health_result
            
            # Add crisis risk assessment if requested
            if request.include_crisis_assessment:
                crisis_risk_result = bert_service.assess_crisis_risk(
                    request.text, 
                    sentiment_result, 
                    mental_health_result
                )
                response_data["crisis_risk"] = crisis_risk_result
        
        return TextAnalysisResponse(**response_data)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing sentiment: {str(e)}")

@router.post("/mental-health", response_model=TextAnalysisResponse)
async def analyze_mental_health(request: TextAnalysisRequest):
    """Analyze mental health indicators in text"""
    try:
        # Perform sentiment analysis first
        sentiment_result = bert_service.analyze_sentiment(request.text)
        
        # Perform mental health analysis
        mental_health_result = bert_service.detect_mental_health_indicators(request.text)
        
        # Perform crisis risk assessment
        crisis_risk_result = bert_service.assess_crisis_risk(
            request.text, 
            sentiment_result, 
            mental_health_result
        )
        
        return TextAnalysisResponse(
            text=request.text,
            sentiment_analysis=sentiment_result,
            mental_health_indicators=mental_health_result,
            crisis_risk=crisis_risk_result,
            analyzed_at=datetime.now().isoformat()
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing mental health: {str(e)}")

@router.post("/crisis-risk", response_model=TextAnalysisResponse)
async def assess_crisis_risk(request: TextAnalysisRequest):
    """Assess crisis risk level in text"""
    try:
        # Perform all analyses for comprehensive risk assessment
        sentiment_result = bert_service.analyze_sentiment(request.text)
        mental_health_result = bert_service.detect_mental_health_indicators(request.text)
        crisis_risk_result = bert_service.assess_crisis_risk(
            request.text, 
            sentiment_result, 
            mental_health_result
        )
        
        return TextAnalysisResponse(
            text=request.text,
            sentiment_analysis=sentiment_result,
            mental_health_indicators=mental_health_result,
            crisis_risk=crisis_risk_result,
            analyzed_at=datetime.now().isoformat()
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error assessing crisis risk: {str(e)}")

@router.post("/batch", response_model=BatchAnalysisResponse)
async def batch_analysis(request: BatchAnalysisRequest):
    """Analyze multiple texts in batch"""
    try:
        analyses = []
        
        for text in request.texts:
            # Perform sentiment analysis
            sentiment_result = bert_service.analyze_sentiment(text)
            
            analysis_data = {
                "text": text,
                "sentiment_analysis": sentiment_result
            }
            
            # Add mental health indicators if requested
            if request.include_mental_health:
                mental_health_result = bert_service.detect_mental_health_indicators(text)
                analysis_data["mental_health_indicators"] = mental_health_result
                
                # Add crisis risk assessment if requested
                if request.include_crisis_assessment:
                    crisis_risk_result = bert_service.assess_crisis_risk(
                        text, 
                        sentiment_result, 
                        mental_health_result
                    )
                    analysis_data["crisis_risk"] = crisis_risk_result
            
            analyses.append(analysis_data)
        
        # Generate summary
        summary = _generate_batch_summary(analyses)
        
        return BatchAnalysisResponse(
            analyses=analyses,
            summary=summary,
            analyzed_at=datetime.now().isoformat()
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error in batch analysis: {str(e)}")

@router.get("/health")
async def analysis_health_check():
    """Check if BERT models are loaded and working"""
    try:
        # Test with a simple text
        test_text = "I am feeling good today."
        sentiment_result = bert_service.analyze_sentiment(test_text)
        
        return {
            "status": "healthy",
            "models_loaded": True,
            "test_analysis": sentiment_result,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        return {
            "status": "unhealthy",
            "models_loaded": False,
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }

def _generate_batch_summary(analyses: List[Dict]) -> Dict:
    """Generate summary statistics for batch analysis"""
    if not analyses:
        return {"error": "No analyses provided"}
    
    # Sentiment summary
    sentiments = [a.get('sentiment_analysis', {}).get('sentiment', 'neutral') for a in analyses]
    sentiment_counts = {}
    for sentiment in sentiments:
        sentiment_counts[sentiment] = sentiment_counts.get(sentiment, 0) + 1
    
    # Crisis risk summary
    crisis_risks = [a.get('crisis_risk', {}).get('risk_level', 'unknown') for a in analyses]
    risk_counts = {}
    for risk in crisis_risks:
        risk_counts[risk] = risk_counts.get(risk, 0) + 1
    
    # Mental health indicators summary
    depression_scores = []
    anxiety_scores = []
    stress_scores = []
    
    for analysis in analyses:
        mental_health = analysis.get('mental_health_indicators', {})
        if mental_health:
            depression_scores.append(mental_health.get('depression_indicators', {}).get('level', 0))
            anxiety_scores.append(mental_health.get('anxiety_indicators', {}).get('level', 0))
            stress_scores.append(mental_health.get('stress_indicators', {}).get('level', 0))
    
    summary = {
        "total_texts": len(analyses),
        "sentiment_distribution": sentiment_counts,
        "crisis_risk_distribution": risk_counts,
        "average_scores": {
            "depression": sum(depression_scores) / len(depression_scores) if depression_scores else 0,
            "anxiety": sum(anxiety_scores) / len(anxiety_scores) if anxiety_scores else 0,
            "stress": sum(stress_scores) / len(stress_scores) if stress_scores else 0
        },
        "high_risk_texts": len([a for a in analyses if a.get('crisis_risk', {}).get('risk_level') == 'high'])
    }
    
    return summary 