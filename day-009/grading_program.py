student_scores = {"Harry": 81, "Ron": 78, "Max": 99, "Jim": 74, "Tom": 62}

grading = {}
for key in student_scores:
    score = student_scores[key]
    if 100 >= score >= 91:
        grading[key] = "Outstanding"
        score = student_scores[key]
    elif 90 >= score >= 80:
        grading[key] = "Exceeds Expectations"
        score = student_scores[key]
    elif 80 >= score >= 71:
        grading[key] = "Acceptable"
        score = student_scores[key]
    elif score <= 70:
        grading[key] = "Fail"
print(grading)