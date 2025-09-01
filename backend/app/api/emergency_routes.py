from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, List
from datetime import datetime

router = APIRouter()

class EmergencyContact(BaseModel):
    name: str
    phone: str
    description: str
    available_24_7: bool = True

class CrisisReport(BaseModel):
    user_id: str
    risk_level: str
    risk_factors: List[str]
    message_content: str
    timestamp: str

# Emergency contacts for India
EMERGENCY_CONTACTS = {
    "mental_health_helpline": EmergencyContact(
        name="Mental Health Helpline India",
        phone="14416",
        description="24/7 mental health support and crisis intervention",
        available_24_7=True
    ),
    "crisis_text_line": EmergencyContact(
        name="Crisis Text Line India",
        phone="Text HOME to 14416",
        description="Text-based crisis support",
        available_24_7=True
    ),
    "emergency_services": EmergencyContact(
        name="Emergency Services",
        phone="112",
        description="General emergency services",
        available_24_7=True
    ),
    "police": EmergencyContact(
        name="Police",
        phone="100",
        description="Police emergency",
        available_24_7=True
    ),
    "ambulance": EmergencyContact(
        name="Ambulance",
        phone="102",
        description="Medical emergency",
        available_24_7=True
    )
}

# In-memory storage for crisis reports (replace with database in production)
crisis_reports = []

@router.get("/contacts")
async def get_emergency_contacts():
    """Get all emergency contact information"""
    return {
        "contacts": {k: v.dict() for k, v in EMERGENCY_CONTACTS.items()},
        "last_updated": datetime.now().isoformat()
    }

@router.get("/contacts/{contact_type}")
async def get_emergency_contact(contact_type: str):
    """Get specific emergency contact information"""
    if contact_type not in EMERGENCY_CONTACTS:
        raise HTTPException(status_code=404, detail="Emergency contact not found")
    
    return {
        "contact": EMERGENCY_CONTACTS[contact_type].dict(),
        "retrieved_at": datetime.now().isoformat()
    }

@router.post("/crisis-report")
async def report_crisis(report: CrisisReport):
    """Report a crisis situation for monitoring and intervention"""
    try:
        # Add timestamp if not provided
        if not report.timestamp:
            report.timestamp = datetime.now().isoformat()
        
        # Store crisis report
        crisis_reports.append(report.dict())
        
        # Determine appropriate response based on risk level
        response = _generate_crisis_response(report.risk_level, report.risk_factors)
        
        return {
            "message": "Crisis report received",
            "report_id": len(crisis_reports),
            "response": response,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error reporting crisis: {str(e)}")

@router.get("/crisis-reports")
async def get_crisis_reports(limit: int = 50):
    """Get recent crisis reports (for monitoring purposes)"""
    try:
        # Return most recent reports
        recent_reports = crisis_reports[-limit:] if len(crisis_reports) > limit else crisis_reports
        
        return {
            "reports": recent_reports,
            "total_reports": len(crisis_reports),
            "retrieved_at": datetime.now().isoformat()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving crisis reports: {str(e)}")

@router.get("/crisis-stats")
async def get_crisis_statistics():
    """Get crisis statistics for monitoring and analysis"""
    try:
        if not crisis_reports:
            return {
                "total_reports": 0,
                "risk_level_distribution": {},
                "recent_activity": False,
                "generated_at": datetime.now().isoformat()
            }
        
        # Calculate risk level distribution
        risk_levels = [report.get('risk_level', 'unknown') for report in crisis_reports]
        risk_distribution = {}
        for risk in risk_levels:
            risk_distribution[risk] = risk_distribution.get(risk, 0) + 1
        
        # Calculate recent activity (last 24 hours)
        recent_cutoff = datetime.now().timestamp() - (24 * 60 * 60)  # 24 hours ago
        recent_reports = [
            report for report in crisis_reports
            if datetime.fromisoformat(report['timestamp']).timestamp() > recent_cutoff
        ]
        
        # Most common risk factors
        all_risk_factors = []
        for report in crisis_reports:
            all_risk_factors.extend(report.get('risk_factors', []))
        
        risk_factor_counts = {}
        for factor in all_risk_factors:
            risk_factor_counts[factor] = risk_factor_counts.get(factor, 0) + 1
        
        # Get top risk factors
        top_risk_factors = sorted(risk_factor_counts.items(), key=lambda x: x[1], reverse=True)[:5]
        
        return {
            "total_reports": len(crisis_reports),
            "risk_level_distribution": risk_distribution,
            "recent_activity": {
                "reports_last_24h": len(recent_reports),
                "high_risk_last_24h": len([r for r in recent_reports if r.get('risk_level') == 'high'])
            },
            "top_risk_factors": dict(top_risk_factors),
            "generated_at": datetime.now().isoformat()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating crisis statistics: {str(e)}")

@router.get("/intervention-guidelines")
async def get_intervention_guidelines():
    """Get guidelines for crisis intervention based on risk level"""
    guidelines = {
        "high": {
            "immediate_actions": [
                "Provide emergency contact numbers immediately",
                "Encourage calling emergency services if in immediate danger",
                "Stay with the person if possible",
                "Remove any means of self-harm if safe to do so"
            ],
            "professional_help": [
                "Immediate referral to mental health professional",
                "Consider hospitalization if necessary",
                "Contact family or emergency contacts if appropriate"
            ],
            "follow_up": [
                "Schedule immediate follow-up",
                "Monitor closely for next 24-48 hours",
                "Provide ongoing support and resources"
            ]
        },
        "medium": {
            "immediate_actions": [
                "Provide supportive listening",
                "Offer crisis helpline numbers",
                "Assess immediate safety",
                "Encourage professional consultation"
            ],
            "professional_help": [
                "Refer to mental health professional within 24-48 hours",
                "Provide information about local mental health services",
                "Offer to help make appointment"
            ],
            "follow_up": [
                "Check in within 24 hours",
                "Monitor for escalation",
                "Provide ongoing support"
            ]
        },
        "low": {
            "immediate_actions": [
                "Provide supportive listening",
                "Offer general mental health resources",
                "Encourage self-care practices"
            ],
            "professional_help": [
                "Suggest professional consultation if symptoms persist",
                "Provide information about mental health services",
                "Offer ongoing support"
            ],
            "follow_up": [
                "Regular check-ins",
                "Monitor for changes in condition",
                "Provide educational resources"
            ]
        }
    }
    
    return {
        "guidelines": guidelines,
        "last_updated": datetime.now().isoformat()
    }

def _generate_crisis_response(risk_level: str, risk_factors: List[str]) -> Dict:
    """Generate appropriate response based on crisis risk level"""
    
    if risk_level == "high":
        return {
            "urgency": "immediate",
            "message": "This is a high-risk situation requiring immediate attention.",
            "actions": [
                "Call 14416 immediately for mental health support",
                "If in immediate danger, call 112 for emergency services",
                "Remove any means of self-harm if safe to do so",
                "Stay with the person if possible"
            ],
            "professional_help": "Immediate referral to mental health professional required",
            "follow_up": "Monitor closely and provide ongoing support"
        }
    
    elif risk_level == "medium":
        return {
            "urgency": "moderate",
            "message": "This situation requires attention and monitoring.",
            "actions": [
                "Provide supportive listening",
                "Offer crisis helpline numbers",
                "Encourage professional consultation within 24-48 hours"
            ],
            "professional_help": "Refer to mental health professional within 24-48 hours",
            "follow_up": "Check in within 24 hours and monitor for escalation"
        }
    
    else:  # low risk
        return {
            "urgency": "low",
            "message": "Continue providing supportive conversation.",
            "actions": [
                "Provide supportive listening",
                "Offer general mental health resources",
                "Encourage self-care practices"
            ],
            "professional_help": "Suggest professional consultation if symptoms persist",
            "follow_up": "Regular check-ins and ongoing support"
        } 