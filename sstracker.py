import json

class student:
    def __init__(self, name, age, maths, science, m_hour, sci_hour):
        self.name = name
        self.maths = maths
        self.science = science
        self.m_hour = m_hour
        self.sci_hour = sci_hour

        if age < 0 or age > 30:
            print(f"Warning: Our age is invalid for Student")
            self.age = 0
        else:
            self.age = age

    def to_dict(self):
        return {
            "name" : self.name,
            "age" : self.age,
            "maths" : self.maths,
            "science" : self.science,
            "m_hour" : self.m_hour,
            "sci_hour" : self.sci_hour
        }
    def add_study_hours(self,subject,hours):
            if subject == "maths":
                self.m_hour += hours
            elif subject == "science":
                self.sci_hour += hours

def save_student(student_list):
    data = [s.to_dict() for s in student_list]
    with open("student.json", "w") as f:
        json.dump(data, f, indent=4)

def load_student():
    try:
        with open("student.json", "r") as f:
            data = json.load(f)
            student_list = []
            for item in data:
                s = student(
                item["name"],
                item["age"],
                item["maths"],
                item["science"],
                item.get("m_hour", 0),    # load saved hours
                item.get("sci_hour", 0)   # load saved hours
                )
                student_list.append(s)
                print(f"Loaded student: {s.name}, Age: {s.age}, Maths: {s.maths}, Science: {s.science}")
            return student_list
    except FileNotFoundError:
        print("No student data found.")
        return []

if __name__ == "__main__":
    student_list = load_student()
    