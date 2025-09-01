import React, { useState } from 'react';
import './Sidebar.css';

const Sidebar = ({ chatHistory, onLoadChat, onSaveChat }) => {
  const [activeTab, setActiveTab] = useState('history');

  const handlePhoneHelpline = () => {
    // This will be replaced with actual phone functionality
    alert('Phone helpline feature will be implemented later. For now, please call: 14416 (Mental Health Helpline India)');
  };

  const handleTextHelpline = () => {
    // This will be replaced with actual text functionality
    alert('Text helpline feature will be implemented later. For now, please text HOME to 14416 (Mental Health Helpline India)');
  };

  const formatChatTitle = (title) => {
    return title.length > 25 ? title.substring(0, 25) + '...' : title;
  };

  return (
    <div className="sidebar">
      <div className="sidebar-header">
        <h3>Mental Health Assistant</h3>
      </div>

      <div className="sidebar-tabs">
        <button
          className={`tab-button ${activeTab === 'history' ? 'active' : ''}`}
          onClick={() => setActiveTab('history')}
        >
          📚 Chat History
        </button>
        <button
          className={`tab-button ${activeTab === 'helpline' ? 'active' : ''}`}
          onClick={() => setActiveTab('helpline')}
        >
          🆘 Helpline
        </button>
      </div>

      <div className="sidebar-content">
        {activeTab === 'history' && (
          <div className="history-section">
            <div className="section-header">
              <h4>Previous Conversations</h4>
              {chatHistory.length > 0 && (
                <button className="save-chat-btn" onClick={onSaveChat}>
                  Save Current Chat
                </button>
              )}
            </div>
            
            {chatHistory.length === 0 ? (
              <div className="empty-history">
                <p>No previous conversations yet.</p>
                <p>Start chatting to see your history here.</p>
              </div>
            ) : (
              <div className="chat-list">
                {chatHistory.map((chat) => (
                  <div
                    key={chat.id}
                    className="chat-item"
                    onClick={() => onLoadChat(chat.id)}
                  >
                    <div className="chat-item-header">
                      <h5>{formatChatTitle(chat.title)}</h5>
                      <span className="chat-date">{new Date(chat.timestamp).toLocaleDateString()}</span>
                    </div>
                    <p className="chat-preview">
                      {chat.messages.length > 0 
                        ? chat.messages[0].text.substring(0, 50) + '...'
                        : 'Empty conversation'
                      }
                    </p>
                    <span className="message-count">{chat.messages.length} messages</span>
                  </div>
                ))}
              </div>
            )}
          </div>
        )}

        {activeTab === 'helpline' && (
          <div className="helpline-section">
            <div className="section-header">
              <h4>Emergency Helpline</h4>
              <p>If you're in crisis, please reach out for help immediately.</p>
            </div>

            <div className="helpline-options">
              <div className="helpline-card">
                <div className="helpline-icon">📞</div>
                <h5>Phone Helpline</h5>
                <p>Talk to a trained counselor over the phone</p>
                <button className="helpline-btn phone" onClick={handlePhoneHelpline}>
                  Call Now
                </button>
                <div className="helpline-info">
                  <strong>14416</strong> - Mental Health Helpline India
                  <br />
                  Available 24/7
                </div>
              </div>

              <div className="helpline-card">
                <div className="helpline-icon">💬</div>
                <h5>Text Helpline</h5>
                <p>Get support via text message</p>
                <button className="helpline-btn text" onClick={handleTextHelpline}>
                  Text Now
                </button>
                <div className="helpline-info">
                  <strong>Text HOME to 14416</strong>
                  <br />
                  Mental Health Helpline India
                </div>
              </div>

              <div className="emergency-notice">
                <h6>⚠️ Emergency</h6>
                <p>If you're in immediate danger, call 112 or go to the nearest emergency room.</p>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default Sidebar; 