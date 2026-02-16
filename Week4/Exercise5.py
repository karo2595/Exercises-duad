#Exercise 5

scores = []

print("Write the scores you got, when you have finished, please type -1 ")
while True:
    scores1 = int(input("Enter a score: "))
    if scores1 == -1:
        break
    scores.append(scores1)

approved_scores = 0
failed_scores = 0
for score in scores:
    if score >= 70:
        approved_scores = approved_scores + 1

    if score < 70:
        failed_scores = failed_scores + 1

print(f"You have {approved_scores} approved scores!")
print(f"You have {failed_scores} failed scores")

sum_approved = 0
for score in scores:
    if score > 70:
        sum_approved = sum_approved + score
        average_approved = sum_approved / approved_scores
        print(f"The average of the approved scores is: {average_approved}")

if score < 70:
    print("You dont have approved scores, there is no existing average for this")

sum_failed = 0
for score in scores:
    if score < 70:
        sum_failed = sum_failed + score
        average_failed = sum_failed / failed_scores
print(f"The average of the failed scores is: {average_failed}")
if score > 70:
    print("You dont have failed scores, there is no average for this")

sum_scores = 0
number_of_scores = 0

for score in scores:
    sum_scores = sum_scores + score
    number_of_scores = number_of_scores + 1

prom_scores = sum_scores / number_of_scores
print(f"The average of the total score is: {prom_scores}")
