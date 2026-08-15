# student-portal/login.py

class LoginManager:
    def __init__(self):
        self.is_authenticated = False
        self.current_user = None

    def login(self, username, password):
        # TODO: Implement login logic
        pass

    def logout(self):
        self.is_authenticated = False
        self.current_user = None

# student-portal/login.py

class LoginManager:
    def __init__(self):
        self.is_authenticated = False
        self.current_user = None

    def validate_username(self, username):
        if not username or len(username) < 4:
            return False
        if not username.isalnum():
            return False
        return True

    def login(self, username, password):
        if not self.validate_username(username):
            return False
        # TODO: Implement password logic
        pass

    def logout(self):
        self.is_authenticated = False
        self.current_user = None       