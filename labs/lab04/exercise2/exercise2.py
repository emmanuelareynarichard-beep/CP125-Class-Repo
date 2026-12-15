# Lab 04 Exercise 2: Judges' Final Score
def calculate_final_score(score):
    score.remove()
        
    if len(score)<3:
        final_score =0
    else:
        average = sum(score)/len(score)
        final_score= average
    
calculate_final_score([7, 9, 8, 10, 6])