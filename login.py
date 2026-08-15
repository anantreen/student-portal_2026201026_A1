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

# student-portal/login.py

class LoginManager:
    def __init__(self):
        self.is_authenticated = False
        self.current_user = None

    def validate_username(self, username):
        if not username or len(username) < 4:
            return False
        return username.isalnum()

    def validate_password(self, password):
        if not password or len(password) < 8:
            return False
        if not any(char.isdigit() for char in password):
            return False
        return True

    def login(self, username, password):
        if not self.validate_username(username):
            return False
        if not self.validate_password(password):
            return False
        
        # Mocking successful authentication for now
        self.is_authenticated = True
        self.current_user = username
        return True

    def logout(self):
        self.is_authenticated = False
        self.current_user = None
















