scores = input("Enter the scores: ").split(", ")
high_score = 0
for n in range(0, len(scores)):
    scores[n] = int(scores[n])
    if high_score < scores[n]:
        high_score = scores[n]
print(f"The highest score is: {high_score}")