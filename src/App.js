import React, { useState } from 'react';
import './App.css';
import ChatInterface from './components/ChatInterface';
import Sidebar from './components/Sidebar';

function App() {
  const [chatHistory, setChatHistory] = useState([]);
  const [currentChat, setCurrentChat] = useState([]);

  const addMessage = (message, isUser = true, analysisData = null) => {
    const newMessage = {
      id: Date.now(),
      text: message,
      isUser,
      timestamp: new Date().toLocaleTimeString(),
      ...(analysisData && {
        sentiment_analysis: analysisData.sentiment_analysis,
        mental_health_indicators: analysisData.mental_health_indicators,
        crisis_risk: analysisData.crisis_risk
      })
    };
    setCurrentChat(prev => [...prev, newMessage]);
  };

  const saveChat = () => {
    if (currentChat.length > 0) {
      const chatSession = {
        id: Date.now(),
        title: `Chat Session ${new Date().toLocaleDateString()}`,
        messages: [...currentChat],
        timestamp: new Date().toLocaleString()
      };
      setChatHistory(prev => [...prev, chatSession]);
      setCurrentChat([]);
    }
  };

  const loadChat = (chatId) => {
    const chat = chatHistory.find(c => c.id === chatId);
    if (chat) {
      setCurrentChat([...chat.messages]);
    }
  };

  return (
    <div className="App">
      <div className="app-container">
        <Sidebar 
          chatHistory={chatHistory}
          onLoadChat={loadChat}
          onSaveChat={saveChat}
        />
        <ChatInterface 
          messages={currentChat}
          onSendMessage={addMessage}
        />
      </div>
    </div>
  );
}

export default App;
