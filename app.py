from flask import Flask, request, session
from flask_restful import Api, Resource
from flask_migrate import Migrate
from config import Config
from models import db, bcrypt, User, Task

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
bcrypt.init_app(app)
migrate = Migrate(app, db)
api = Api(app)

# Authentication endpoints
class Signup(Resource):
    def post(self):
        data = request.get_json() or {}
        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            return {"error": "Username and password are required."}, 400

        if User.query.filter_by(username=username).first():
            return {"error": "Username already taken."}, 409

        try:
            # Create new user and start a session
            user = User(username=username)
            user.password_hash = password
            db.session.add(user)
            db.session.commit()

            session['user_id'] = user.id
            return user.to_dict(), 201
        except ValueError as e:
            return {"error": str(e)}, 422


class Login(Resource):
    def post(self):
        data = request.get_json() or {}
        username = data.get('username')
        password = data.get('password')

        user = User.query.filter_by(username=username).first()

        if not user or not user.authenticate(password):
            return {"error": "Invalid username or password."}, 401

        # Save logged-in user's ID in the session
        session['user_id'] = user.id
        return user.to_dict(), 200


class Logout(Resource):
    def delete(self):
        if session.get('user_id'):
            session.pop('user_id', None)
            return {}, 204
        return {"error": "Unauthorized request."}, 401


class CheckSession(Resource):
    def get(self):
        user_id = session.get('user_id')
        if user_id:
            user = User.query.get(user_id)
            if user:
                return user.to_dict(), 200
        return {"error": "Unauthorized"}, 401


# Task CRUD endpoints (only for the logged-in user)
class TaskListResource(Resource):
    def get(self):
        user_id = session.get('user_id')
        if not user_id:
            return {"error": "Unauthorized"}, 401

        # Support pagination using query parameters
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)

        tasks_pagination = Task.query.filter_by(user_id=user_id)\
            .order_by(Task.created_at.desc())\
            .paginate(page=page, per_page=per_page, error_out=False)

        return {
            "tasks": [task.to_dict() for task in tasks_pagination.items],
            "total": tasks_pagination.total,
            "page": tasks_pagination.page,
            "pages": tasks_pagination.pages,
            "has_next": tasks_pagination.has_next,
            "has_prev": tasks_pagination.has_prev
        }, 200

    def post(self):
        user_id = session.get('user_id')
        if not user_id:
            return {"error": "Unauthorized"}, 401

        data = request.get_json() or {}
        title = data.get('title')
        if not title:
            return {"error": "Title field is required."}, 400

        # Create a new task linked to the logged-in user
        task = Task(
            title=title,
            description=data.get('description', ''),
            completed=data.get('completed', False),
            user_id=user_id
        )

        db.session.add(task)
        db.session.commit()

        return task.to_dict(), 201


class TaskResource(Resource):
    def patch(self, task_id):
        user_id = session.get('user_id')
        if not user_id:
            return {"error": "Unauthorized"}, 401

        task = Task.query.get(task_id)
        if not task:
            return {"error": "Task not found."}, 404

        # Ensure users can only modify their own task
        if task.user_id != user_id:
            return {"error": "Forbidden: You do not own this resource."}, 403

        data = request.get_json() or {}
        if 'title' in data:
            task.title = data['title']
        if 'description' in data:
            task.description = data['description']
        if 'completed' in data:
            task.completed = data['completed']

        db.session.commit()
        return task.to_dict(), 200

    def delete(self, task_id):
        user_id = session.get('user_id')
        if not user_id:
            return {"error": "Unauthorized"}, 401

        task = Task.query.get(task_id)
        if not task:
            return {"error": "Task not found."}, 404

        # Prevent deletion of another user's task
        if task.user_id != user_id:
            return {"error": "Forbidden: You do not own this resource."}, 403

        db.session.delete(task)
        db.session.commit()
        return {}, 204


# Register API routes
api.add_resource(Signup, '/signup')
api.add_resource(Login, '/login')
api.add_resource(Logout, '/logout')
api.add_resource(CheckSession, '/check_session')

api.add_resource(TaskListResource, '/tasks')
api.add_resource(TaskResource, '/tasks/<int:task_id>')


if __name__ == '__main__':
    app.run(port=5555, debug=True)