import React, { useState, useRef, useEffect } from 'react';
import './ChatInterface.css';
import apiService from '../services/api';

const ChatInterface = ({ messages, onSendMessage }) => {
  const [inputMessage, setInputMessage] = useState('');
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const [isLoading, setIsLoading] = useState(false);

  const handleSendMessage = async (e) => {
    e.preventDefault();
    if (inputMessage.trim() && !isLoading) {
      setIsLoading(true);
      
      try {
        // Add user message
        onSendMessage(inputMessage, true);
        
        // Send to API and get BERT-powered response
        const response = await apiService.sendMessage(inputMessage);
        
        // Add AI response with analysis data
        onSendMessage(response.text, false, {
          sentiment_analysis: response.sentiment_analysis,
          mental_health_indicators: response.mental_health_indicators,
          crisis_risk: response.crisis_risk
        });
        
        setInputMessage('');
      } catch (error) {
        console.error('Error sending message:', error);
        // Fallback response if API fails
        onSendMessage("I'm having trouble connecting right now, but I'm here to listen. Could you tell me more about how you're feeling?", false);
      } finally {
        setIsLoading(false);
      }
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      handleSendMessage(e);
    }
  };

  return (
    <div className="chat-interface">
      <div className="chat-header">
        <div className="header-content">
          <div className="header-text">
            <h2>Mental Health Assistant</h2>
            <p>Your safe space to talk and get support</p>
          </div>
          <div className="user-profile">
            <button className="profile-button">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M12 12C14.21 12 16 10.21 16 8C16 5.79 14.21 4 12 4C9.79 4 8 5.79 8 8C8 10.21 9.79 12 12 12ZM12 14C9.33 14 4 15.34 4 18V20H20V18C20 15.34 14.67 14 12 14Z" fill="currentColor"/>
              </svg>
            </button>
          </div>
        </div>
      </div>
      
      <div className="messages-container">
        {messages.length === 0 ? (
          <div className="welcome-message">
            <div className="welcome-icon">💙</div>
            <h3>Welcome to your Mental Health Assistant</h3>
            <p>I'm here to listen, support, and help you through difficult times. Feel free to share anything that's on your mind.</p>
            <p>Remember: You're not alone, and it's okay to not be okay.</p>
          </div>
        ) : (
          messages.map((message) => (
            <div
              key={message.id}
              className={`message ${message.isUser ? 'user-message' : 'bot-message'}`}
            >
              <div className="message-content">
                <p>{message.text}</p>
                <span className="message-time">{message.timestamp}</span>
              </div>
            </div>
          ))
        )}
        <div ref={messagesEndRef} />
      </div>

      <form className="message-input-container" onSubmit={handleSendMessage}>
        <div className="input-wrapper">
          <textarea
            value={inputMessage}
            onChange={(e) => setInputMessage(e.target.value)}
            onKeyPress={handleKeyPress}
            placeholder="Type your message here..."
            className="message-input"
            rows="1"
          />
          <button type="submit" className="send-button" disabled={!inputMessage.trim() || isLoading}>
            {isLoading ? (
              <div className="loading-spinner"></div>
            ) : (
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z" fill="currentColor"/>
              </svg>
            )}
          </button>
        </div>
      </form>
    </div>
  );
};

export default ChatInterface; 