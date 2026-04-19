def get_grade(marks):
    if marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    else:
        return "F"

def get_status(marks):
    return "Pass ✅" if marks >= 50 else "Fail ❌"