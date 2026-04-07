class UniversityCalculator:
    @staticmethod
    def calculate_grade_and_point(marks):
        if marks >= 80:
            return 'A+', 4.00
        elif marks >= 75:
            return 'A', 3.75
        elif marks >= 70:
            return 'A-', 3.50
        elif marks >= 65:
            return 'B+', 3.25
        elif marks >= 60:
            return 'B', 3.00
        elif marks >= 55:
            return 'B-', 2.75
        elif marks >= 50:
            return 'C+', 2.50
        elif marks >= 45:
            return 'C', 2.25
        elif marks >= 40:
            return 'D', 2.00
        else:
            return 'F', 0.00

    @staticmethod
    def get_grade_description(gpa):
        if gpa >= 3.75:
            return 'Outstanding'
        elif gpa >= 3.50:
            return 'Excellent'
        elif gpa >= 3.25:
            return 'Very Good'
        elif gpa >= 3.00:
            return 'Good'
        elif gpa >= 2.75:
            return 'Satisfactory'
        elif gpa >= 2.50:
            return 'Average'
        elif gpa >= 2.25:
            return 'Below Average'
        elif gpa >= 2.00:
            return 'Poor'
        else:
            return 'Fail'

    @staticmethod
    def get_class_rank(cgpa):
        if cgpa >= 3.75:
            return 'First Class (Honors)'
        elif cgpa >= 3.00:
            return 'First Class'
        elif cgpa >= 2.50:
            return 'Second Class'
        elif cgpa >= 2.00:
            return 'Third Class'
        else:
            return 'Not Qualified'