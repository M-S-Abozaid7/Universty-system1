
class Student:
    def __init__(self, university, name, student_id, grade, term, specialization=""):
        self.university = university.strip().title()
        self.name = ' '.join(name.strip().split()).title()
        self.student_id = student_id.strip()
        self.grade = grade.strip().lower()
        self.term = term.strip().lower()
        self.specialization = specialization.strip().upper()

class UniversitySystem:
    def __init__(self, student):
        self.student = student

    def show_materials(self):
        s = self.student

        if s.university == "Cis":
            if s.grade == "1st":
                if s.term == "1st_term":
                    return ["Physics", "CS", "D.Math", "English", "C#"]
                elif s.term == "2nd_term":
                    return ["IT", "IS", "OOP", "Logic", "D.I.C", "Prop1"]

            elif s.grade == "2nd":
                if s.term == "1st_term":
                    return ["Arc & Org", "Web", "OS1", "Data", "Linear"]
                elif s.term == "2nd_term":
                    return ["Database", "Prop2", "Data.C", "Graphics", "Ele"]

            elif s.grade == "3rd":
                if s.term == "1st_term":
                    return self.__get_materials_3rd_term1()
                elif s.term == "2nd_term":
                    return self.__get_materials_3rd_term2()

            elif s.grade == "4th":
                if s.term == "1st_term":
                    return self.__get_materials_4th_term1()
                elif s.term == "2nd_term":
                    return self.__get_materials_4th_term2()

        elif s.university == "Dentist":
            if s.term in ["1st_term", "2nd_term"]:
                return ["Dental subjects are currently unspecified"]
        return None

    def __get_materials_3rd_term1(self):
        spec = self.student.specialization
        if spec == "CS":
            return ["SW", "Net", "Assembly", "Alg", "Logic"]
        elif spec == "IT":
            return ["Elec2", "SW", "Net", "Research", "Database2"]
        elif spec == "IS":
            return ["HCL", "E-Business", "System", "Net", "IIS"]
        return None

    def __get_materials_3rd_term2(self):
        spec = self.student.specialization
        if spec == "CS":
            return ["SW2", "Ai1", "OS2", "Computer Language Design", "Processing Digital Notifications"]
        elif spec == "IT":
            return ["SR", "SC", "Net P", "Image", "HCI"]
        elif spec == "IS":
            return ["HCL", "E-Business", "System D", "Net P", "IS"]
        return None

    def __get_materials_4th_term1(self):
        spec = self.student.specialization
        if spec == "CS":
            return ["NLP", "Lot", "DS"]
        elif spec == "IT":
            return ["Mesh Maword"]
        elif spec == "IS":
            return ["DD", "PM", "DSS"]
        return None

    def __get_materials_4th_term2(self):
        spec = self.student.specialization
        if spec == "CS":
            return ["ES", "Arab", "Neural", "Compiler", "Knowledge System"]
        elif spec in ["IT", "IS"]:
            return ["NON"]
        return None


# ------------ Start of Program ------------

valid_grades = ["1st", "2nd", "3rd", "4th"]
valid_terms = ["1st_term", "2nd_term"]
valid_specializations = ["CS", "IT", "IS"]

university = input("Please Enter Your University (CIS or Dentist): ")
name = input("Please Enter Your Name: ")
student_id = input("Please Enter Your ID: ")

grade = input("Enter Your Grade (1st, 2nd, 3rd, 4th): ").lower()
if grade not in valid_grades:
    print("❌ Invalid grade. Please enter one of: 1st, 2nd, 3rd, 4th")
    exit()

term = input("Enter Your Term (1st_term or 2nd_term): ").lower()
if term not in valid_terms:
    print("❌ Invalid term. Please enter either: 1st_term or 2nd_term")
    exit()

specialization = ""
if grade in ["3rd", "4th"]:
    specialization = input("Enter Your Specialization (CS, IT, IS): ").upper()
    if specialization not in valid_specializations:
        print("❌ Invalid specialization. Please enter: CS, IT, or IS")
        exit()

student = Student(university, name, student_id, grade, term, specialization)
system = UniversitySystem(student)
materials = system.show_materials()

print(f"\n👋 Hello {student.name}, You study in the college of {student.university}")
print(f"🎓 Your ID: {student.student_id}")
print(f"📘 Grade: {student.grade.capitalize()} | 📅 Term: {student.term}")

if materials:
    print("📚 Your Materials:")
    for subject in materials:
        print(f" - {subject}")
    print("✅ GOOD TERM")
else:
    print("❌ Unfortunately, your data does not match our records.")
