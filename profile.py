# student-portal/profile.py

class StudentProfile:
    def __init__(self):
        pass

# student-portal/profile.py

class StudentProfile:
    def __init__(self, student_id, first_name, last_name, email, major):
        self.student_id = student_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.major = major
        self.enrollment_status = "Active"

# student-portal/profile.py

class StudentProfile:
    def __init__(self, student_id, first_name, last_name, email, major):
        self.student_id = student_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.major = major
        self.enrollment_status = "Active"

    def display_profile(self):
        print("=== Student Profile ===")
        print(f"Name: {self.first_name} {self.last_name}")
        print(f"ID: {self.student_id}")
        print(f"Email: {self.email}")
        print(f"Major: {self.major}")
        print(f"Status: {self.enrollment_status}")




