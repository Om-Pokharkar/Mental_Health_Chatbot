# Mental Health Chatbot with BERT Integration

A comprehensive mental health chatbot application that uses BERT (Bidirectional Encoder Representations from Transformers) for sentiment analysis, mental health assessment, and crisis detection. Built with React.js frontend and FastAPI backend.

## 🌟 Features

### Frontend (React.js)
- **Dark Theme UI** - Modern, calming interface designed for mental health support
- **Real-time Chat** - Interactive conversation with AI-powered responses
- **Chat History** - Save and load previous conversations
- **Emergency Helpline** - Quick access to crisis support (14416, 112)
- **User Profile** - Profile management and settings
- **Responsive Design** - Works on desktop and mobile devices

### Backend (FastAPI + BERT)
- **BERT Sentiment Analysis** - Advanced text analysis using pre-trained models
- **Mental Health Detection** - Identify depression, anxiety, and stress indicators
- **Crisis Risk Assessment** - Real-time crisis detection and intervention
- **Conversation Management** - Store and analyze chat sessions
- **Emergency Integration** - Crisis reporting and intervention guidelines

## 🚀 Quick Start

### Prerequisites
- Node.js (v14 or higher)
- Python (v3.8 or higher)
- pip (Python package manager)

### 1. Clone the Repository
```bash
git clone <repository-url>
cd project
```

### 2. Frontend Setup
```bash
# Install dependencies
npm install

# Start the React development server
npm start
```
The frontend will be available at `http://localhost:3000`

### 3. Backend Setup
```bash
# Navigate to backend directory
cd backend

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install Python dependencies
pip install -r requirements.txt

# Start the FastAPI server
python main.py
```
The backend API will be available at `http://localhost:8000`

### 4. Access the Application
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## 📁 Project Structure

```
project/
├── src/                          # React frontend
│   ├── components/               # React components
│   │   ├── ChatInterface.js     # Main chat interface
│   │   ├── ChatInterface.css    # Chat styling
│   │   ├── Sidebar.js           # Sidebar with history & helpline
│   │   └── Sidebar.css          # Sidebar styling
│   ├── services/                # API services
│   │   └── api.js              # Backend communication
│   ├── App.js                   # Main React app
│   └── App.css                  # Global styling
├── backend/                      # Python backend
│   ├── app/
│   │   ├── api/                 # API routes
│   │   │   ├── chat_routes.py   # Chat endpoints
│   │   │   ├── analysis_routes.py # BERT analysis endpoints
│   │   │   └── emergency_routes.py # Crisis endpoints
│   │   ├── services/            # Business logic
│   │   │   ├── bert_service.py  # BERT model integration
│   │   │   └── chat_service.py  # Chat management
│   │   ├── models/              # Data models
│   │   └── utils/               # Utility functions
│   ├── main.py                  # FastAPI application
│   └── requirements.txt         # Python dependencies
└── README.md                    # This file
```

## 🔧 API Endpoints

### Chat Endpoints
- `POST /api/chat/send-message` - Send message and get AI response
- `POST /api/chat/conversations` - Create new conversation
- `GET /api/chat/conversations/{user_id}` - Get user conversations
- `GET /api/chat/conversations/{id}/messages` - Get conversation messages
- `DELETE /api/chat/conversations/{id}` - Delete conversation
- `POST /api/chat/conversations/{id}/analyze` - Analyze conversation with BERT

### Analysis Endpoints
- `POST /api/analysis/sentiment` - Analyze text sentiment
- `POST /api/analysis/mental-health` - Detect mental health indicators
- `POST /api/analysis/crisis-risk` - Assess crisis risk level
- `POST /api/analysis/batch` - Batch analysis of multiple texts
- `GET /api/analysis/health` - Check BERT model status

### Emergency Endpoints
- `GET /api/emergency/contacts` - Get emergency contact information
- `POST /api/emergency/crisis-report` - Report crisis situation
- `GET /api/emergency/crisis-stats` - Get crisis statistics
- `GET /api/emergency/intervention-guidelines` - Get intervention guidelines

## 🧠 BERT Integration

### Models Used
- **Sentiment Analysis**: `cardiffnlp/twitter-roberta-base-sentiment-latest`
- **Mental Health Detection**: Custom keyword-based analysis with BERT embeddings
- **Crisis Detection**: Multi-factor risk assessment algorithm

### Features
- **Real-time Analysis**: Instant sentiment and mental health assessment
- **Crisis Detection**: Automatic identification of high-risk situations
- **Personalized Responses**: AI responses based on emotional state
- **Safety Measures**: Content filtering and crisis intervention protocols

## 🆘 Emergency Features

### Indian Emergency Numbers
- **Mental Health Helpline**: 14416 (24/7)
- **Crisis Text Line**: Text HOME to 14416
- **Emergency Services**: 112
- **Police**: 100
- **Ambulance**: 102

### Crisis Detection
- **High Risk**: Immediate intervention required
- **Medium Risk**: Monitor closely, suggest professional help
- **Low Risk**: Continue supportive conversation
- **Minimal Risk**: Normal conversation flow

## 🔒 Privacy & Security

### Data Protection
- **Local Storage**: Conversations stored locally during development
- **Encryption**: All API communications use HTTPS
- **Anonymization**: Personal identifiers removed from analysis
- **Consent**: User consent required for data processing

### Safety Measures
- **Content Filtering**: Harmful content detection and filtering
- **Crisis Protocols**: Automatic crisis intervention when needed
- **Professional Disclaimer**: Clear limitations of AI support
- **Human Escalation**: Path to human counselors when appropriate

## 🛠️ Development

### Adding New Features
1. **Frontend**: Add components in `src/components/`
2. **Backend**: Add routes in `backend/app/api/`
3. **BERT Models**: Extend `bert_service.py` for new analysis types
4. **Testing**: Test both frontend and backend thoroughly

### Customizing BERT Models
1. **Fine-tuning**: Use mental health datasets for model training
2. **New Indicators**: Add detection for specific mental health conditions
3. **Response Generation**: Improve AI response quality and safety
4. **Performance**: Optimize model loading and inference speed

## 🚀 Deployment

### Frontend Deployment
```bash
# Build for production
npm run build

# Deploy to hosting service (Netlify, Vercel, etc.)
```

### Backend Deployment
```bash
# Using Docker
docker build -t mental-health-chatbot .
docker run -p 8000:8000 mental-health-chatbot

# Using cloud platforms (AWS, GCP, Azure)
# Follow platform-specific deployment guides
```

## 📊 Monitoring & Analytics

### Metrics Tracked
- **User Engagement**: Conversation frequency and duration
- **Crisis Interventions**: Success rates and outcomes
- **Model Performance**: BERT analysis accuracy and speed
- **System Health**: API response times and error rates

### Health Checks
- **Frontend**: React app status and performance
- **Backend**: FastAPI server and BERT model status
- **Database**: Connection and query performance
- **External APIs**: Third-party service availability

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Important Disclaimer

This application is designed to provide mental health support and crisis detection, but it is not a replacement for professional mental health care. Always seek professional help for serious mental health concerns.

**For immediate crisis support:**
- Call 14416 (Mental Health Helpline India)
- Text HOME to 14416 (Crisis Text Line)
- Call 112 for emergency services

## 🆘 Crisis Resources

- **National Mental Health Helpline**: 14416
- **Crisis Text Line**: Text HOME to 14416
- **Emergency Services**: 112
- **Police**: 100
- **Ambulance**: 102

Remember: You are not alone, and help is always available.
