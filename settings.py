# student-portal/settings.py

class Settings:
    def __init__(self, student_id):
        self.student_id = student_id

# student-portal/settings.py

class Settings:
    def __init__(self, student_id):
        self.student_id = student_id
        self.theme = "Light"
        self.email_notifications = True
        self.language = "English"

# student-portal/settings.py

class Settings:
    def __init__(self, student_id):
        self.student_id = student_id
        self.theme = "Light"
        self.email_notifications = True
        self.language = "English"

    def display_settings(self):
        print("\n--- User Settings ---")
        print(f"Theme: {self.theme}")
        print(f"Email Notifications: {'On' if self.email_notifications else 'Off'}")
        print(f"Language: {self.language}")



