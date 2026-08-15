# student-portal/dashboard.py

class Dashboard:
    def __init__(self, student_profile):
        self.profile = student_profile

# student-portal/dashboard.py

class Dashboard:
    def __init__(self, student_profile):
        self.profile = student_profile
        self.gpa = 0.0
        self.credits_earned = 0

    def load_academic_summary(self):
        # Simulating a database fetch
        self.gpa = 3.8
        self.credits_earned = 45

# student-portal/dashboard.py

class Dashboard:
    def __init__(self, student_profile):
        self.profile = student_profile
        self.gpa = 0.0
        self.credits_earned = 0

    def load_academic_summary(self):
        self.gpa = 3.8
        self.credits_earned = 45

    def show_navigation(self):
        print("\nNavigation Menu:")
        print("1. View Profile")
        print("2. View Grades")
        print("3. Register for Classes")
        print("4. Settings")
        print("5. Logout")





