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

# student-portal/profile.py

class StudentProfile:
    def __init__(self, student_id: str, first_name: str, last_name: str, email: str, major: str):
        self._validate_student_id(student_id)
        self.student_id = student_id
        self.first_name = first_name.capitalize()
        self.last_name = last_name.capitalize()
        self.email = email.lower()
        self.major = major
        self.enrollment_status = "Active"

    def _validate_student_id(self, student_id: str):
        if not student_id.startswith("STU-") or len(student_id) != 9:
            raise ValueError("Invalid Student ID format. Must be 'STU-XXXXX'.")

    def display_profile(self):
        print("=== Student Profile ===")
        print(f"Name: {self.first_name} {self.last_name}")
        print(f"ID: {self.student_id}")
        print(f"Email: {self.email}")
        print(f"Major: {self.major}")
        print(f"Status: {self.enrollment_status}")



