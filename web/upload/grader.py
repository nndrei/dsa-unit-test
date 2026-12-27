

def grade_question(answer_key, student_answer, question_number):
    if answer_key[question_number] == student_answer[question_number]: return True
    else: return False

def calculate_score(answer_key, student_answers):
    score = 0
    for i in range(len(answer_key)):
        if answer_key[i] == student_answers[i]:
            score += 1
    return score

answer_key = ["A", "B", "C", "D"]
student_answers = ["A", "B", "D", "D"]
is_correct = grade_question(answer_key, student_answers, 2)
print(f"Is question 2 correct? {is_correct}")    ## output:  False
total_score = calculate_score(answer_key, student_answers)
print(f"Total Score: {total_score}")   ## output:  3

