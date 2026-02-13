from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from sqlalchemy import Column, Integer, String, ForeignKey, Text, Boolean, DateTime
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = Column(Integer, primary_key=True)
    username = Column(String(80), unique=True, nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    password_hash = Column(String(128), nullable=False)
    is_admin = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    chat_sessions = db.relationship('ChatSession', backref='user', lazy=True, cascade="all, delete-orphan")
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
        
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.username}>'


class ChatSession(db.Model):
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('user.id'), nullable=False)
    title = Column(String(100), default='New Chat')
    created_at = Column(DateTime, default=datetime.utcnow)
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    language = Column(String(10), default='en')
    
    messages = db.relationship('Message', backref='chat_session', lazy=True, cascade="all, delete-orphan")
    
    def __repr__(self):
        return f'<ChatSession {self.id} - {self.title}>'


class Message(db.Model):
    id = Column(Integer, primary_key=True)
    chat_session_id = Column(Integer, ForeignKey('chat_session.id'), nullable=False)
    content = Column(Text, nullable=False)
    original_content = Column(Text)
    is_from_user = Column(Boolean, default=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    language = Column(String(10), default='en')
    
    def __repr__(self):
        return f'<Message {self.id} - {"User" if self.is_from_user else "Bot"}>'
