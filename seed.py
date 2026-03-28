import random
from faker import Faker
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models
from main import get_password_hash

fake = Faker()

def seed_data():
    models.Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    # Check if data already exists
    if db.query(models.User).count() > 0:
        print("Database already seeded.")
        db.close()
        return

    print("Seeding database with 20 users and ~25 posts each...")
    
    users = []
    for _ in range(20):
        username = fake.unique.user_name()
        full_name = fake.name()
        hashed_password = get_password_hash("password123")
        user = models.User(username=username, full_name=full_name, hashed_password=hashed_password)
        db.add(user)
        users.append(user)
    
    db.commit()
    
    for user in users:
        num_posts = random.randint(20, 30)
        for _ in range(num_posts):
            content = fake.text(max_nb_chars=200) + " " + random.choice(["😀", "🚀", "🔥", "💡", "🎉", "👍", "🙌", "🤔", "👀", "✨"])
            post = models.Post(content=content, owner_id=user.id)
            db.add(post)
            
    db.commit()
    print("Database seeded successfully!")
    db.close()

if __name__ == "__main__":
    seed_data()
