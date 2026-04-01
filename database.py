from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config import DATABASE_URL
from models import Base, User, Article, Term, Question

engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)

def get_user(user_id):
    session = SessionLocal()
    user = session.query(User).filter(User.id == user_id).first()
    session.close()
    return user

def create_or_update_user(user_id, username):
    session = SessionLocal()
    user = session.query(User).filter(User.id == user_id).first()
    if not user:
        user = User(id=user_id, username=username)
        session.add(user)
        session.commit()
    else:
        if user.username != username:
            user.username = username
            session.commit()
    session.close()
    return user

def update_user_settings(user_id, daily_time=None, tasks_per_day=None):
    session = SessionLocal()
    user = session.query(User).filter(User.id == user_id).first()
    if user:
        if daily_time is not None:
            user.daily_time = daily_time
        if tasks_per_day is not None:
            user.tasks_per_day = tasks_per_day
        session.commit()
    session.close()

def get_random_article(exclude_ids=None):
    session = SessionLocal()
    query = session.query(Article)
    if exclude_ids:
        query = query.filter(Article.id.notin_(exclude_ids))
    article = query.order_by(func.random()).first()
    session.close()
    return article

def get_random_terms(limit=3):
    session = SessionLocal()
    terms = session.query(Term).order_by(func.random()).limit(limit).all()
    session.close()
    return terms

def get_random_questions(limit=5):
    session = SessionLocal()
    questions = session.query(Question).order_by(func.random()).limit(limit).all()
    session.close()
    return questions