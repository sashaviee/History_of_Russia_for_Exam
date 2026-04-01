from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Text, JSON
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)          # Telegram user id
    username = Column(String(64))
    daily_time = Column(Time, nullable=True)
    tasks_per_day = Column(Integer, default=5)
    subscribed = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    last_sent = Column(DateTime, nullable=True)     # дата последней рассылки

class Article(Base):
    __tablename__ = 'articles'
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    category = Column(String(50))   # 'ruler' or 'personality'
    period = Column(String(100))

class Term(Base):
    __tablename__ = 'terms'
    id = Column(Integer, primary_key=True)
    term = Column(String(200), nullable=False)
    definition = Column(Text, nullable=False)
    period = Column(String(100))

class Question(Base):
    __tablename__ = 'questions'
    id = Column(Integer, primary_key=True)
    type = Column(String(50))               # 'choice', 'matching', 'exclusion', ...
    question_text = Column(Text, nullable=False)
    data = Column(JSON)                     # варианты, пары и т.д.
    correct_answer = Column(JSON)           # правильный ответ
    explanation = Column(Text)
    difficulty = Column(Integer, default=1)
    period = Column(String(100))

class UserProgress(Base):
    __tablename__ = 'user_progress'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, nullable=False)
    question_id = Column(Integer, nullable=False)
    answer = Column(JSON)
    is_correct = Column(Boolean)
    answered_at = Column(DateTime, default=datetime.utcnow)