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

# student-portal/settings.py

class Settings:
    SUPPORTED_THEMES = ["Light", "Dark", "High Contrast"]
    SUPPORTED_LANGUAGES = ["English", "Spanish", "French"]

    def __init__(self, student_id):
        self.student_id = student_id
        self._theme = "Light"
        self.email_notifications = True
        self._language = "English"

    def update_theme(self, new_theme):
        if new_theme not in self.SUPPORTED_THEMES:
            raise ValueError(f"Unsupported theme. Choose from: {self.SUPPORTED_THEMES}")
        self._theme = new_theme

    def update_language(self, new_language):
        if new_language not in self.SUPPORTED_LANGUAGES:
            raise ValueError(f"Unsupported language. Choose from: {self.SUPPORTED_LANGUAGES}")
        self._language = new_language

    def display_settings(self):
        print("\n--- User Settings ---")
        print(f"Theme: {self._theme}")
        print(f"Email Notifications: {'On' if self.email_notifications else 'Off'}")
        print(f"Language: {self._language}")

