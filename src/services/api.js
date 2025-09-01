const API_BASE_URL = 'http://localhost:8000/api';

class ApiService {
    constructor() {
        this.baseURL = API_BASE_URL;
    }

    async makeRequest(endpoint, options = {}) {
        const url = `${this.baseURL}${endpoint}`;
        const config = {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers,
            },
            ...options,
        };

        try {
            const response = await fetch(url, config);
            
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            
            return await response.json();
        } catch (error) {
            console.error('API request failed:', error);
            throw error;
        }
    }

    // Chat API methods
    async sendMessage(text, userId = null, conversationId = null) {
        const payload = {
            text,
            user_id: userId,
            conversation_id: conversationId,
        };

        return this.makeRequest('/chat/send-message', {
            method: 'POST',
            body: JSON.stringify(payload),
        });
    }

    async createConversation(userId, title = null) {
        const payload = {
            user_id: userId,
            title,
        };

        return this.makeRequest('/chat/conversations', {
            method: 'POST',
            body: JSON.stringify(payload),
        });
    }

    async getUserConversations(userId) {
        return this.makeRequest(`/chat/conversations/${userId}`);
    }

    async getConversationMessages(conversationId) {
        return this.makeRequest(`/chat/conversations/${conversationId}/messages`);
    }

    async deleteConversation(conversationId) {
        return this.makeRequest(`/chat/conversations/${conversationId}`, {
            method: 'DELETE',
        });
    }

    async analyzeConversation(conversationId) {
        return this.makeRequest(`/chat/conversations/${conversationId}/analyze`, {
            method: 'POST',
        });
    }

    // Analysis API methods
    async analyzeSentiment(text, includeMentalHealth = true, includeCrisisAssessment = true) {
        const payload = {
            text,
            include_mental_health: includeMentalHealth,
            include_crisis_assessment: includeCrisisAssessment,
        };

        return this.makeRequest('/analysis/sentiment', {
            method: 'POST',
            body: JSON.stringify(payload),
        });
    }

    async analyzeMentalHealth(text) {
        const payload = {
            text,
            include_mental_health: true,
            include_crisis_assessment: true,
        };

        return this.makeRequest('/analysis/mental-health', {
            method: 'POST',
            body: JSON.stringify(payload),
        });
    }

    async assessCrisisRisk(text) {
        const payload = {
            text,
            include_mental_health: true,
            include_crisis_assessment: true,
        };

        return this.makeRequest('/analysis/crisis-risk', {
            method: 'POST',
            body: JSON.stringify(payload),
        });
    }

    async batchAnalysis(texts, includeMentalHealth = true, includeCrisisAssessment = true) {
        const payload = {
            texts,
            include_mental_health: includeMentalHealth,
            include_crisis_assessment: includeCrisisAssessment,
        };

        return this.makeRequest('/analysis/batch', {
            method: 'POST',
            body: JSON.stringify(payload),
        });
    }

    async checkAnalysisHealth() {
        return this.makeRequest('/analysis/health');
    }

    // Emergency API methods
    async getEmergencyContacts() {
        return this.makeRequest('/emergency/contacts');
    }

    async getEmergencyContact(contactType) {
        return this.makeRequest(`/emergency/contacts/${contactType}`);
    }

    async reportCrisis(userId, riskLevel, riskFactors, messageContent) {
        const payload = {
            user_id: userId,
            risk_level: riskLevel,
            risk_factors: riskFactors,
            message_content: messageContent,
            timestamp: new Date().toISOString(),
        };

        return this.makeRequest('/emergency/crisis-report', {
            method: 'POST',
            body: JSON.stringify(payload),
        });
    }

    async getCrisisReports(limit = 50) {
        return this.makeRequest(`/emergency/crisis-reports?limit=${limit}`);
    }

    async getCrisisStatistics() {
        return this.makeRequest('/emergency/crisis-stats');
    }

    async getInterventionGuidelines() {
        return this.makeRequest('/emergency/intervention-guidelines');
    }

    // Health check
    async healthCheck() {
        return this.makeRequest('/health');
    }
}

// Create and export a singleton instance
const apiService = new ApiService();
export default apiService; 