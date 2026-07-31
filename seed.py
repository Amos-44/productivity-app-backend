from app import app
from models import db, User, Task
from faker import Faker

fake = Faker()

def seed_database():
    # Run database operations inside Flask application context
    with app.app_context():
        print("Clearing existing database tables...")
        Task.query.delete()
        User.query.delete()

        print("Seeding Users...")
        # create demo user for testing
        demo_user = User(username="demo_user")
        demo_user.password_hash = "password123"
        db.session.add(demo_user)

        users = [demo_user]
        # Generate additional fake users
        for _ in range(3):
            user = User(username=fake.unique.user_name())
            user.password_hash = "password123"
            users.append(user)
            db.session.add(user)

        db.session.commit()

        print("Seeding Tasks for all users...")
        # Create multiple tasks for each user
        for user in users:
            for _ in range(15):
                task = Task(
                    title=fake.catch_phrase(),
                    description=fake.sentence(),
                    completed=fake.boolean(),
                    user_id=user.id
                )
                db.session.add(task)

        db.session.commit()
        print("Database successfully seeded! Demo user: demo_user / password123")


if __name__ == '__main__':
    seed_database()