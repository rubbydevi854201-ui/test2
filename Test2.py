grades = {
    "raman": 80,
    "bob" : 60,
    "ashoke":75,
    "ram": 95,
    "alex":97
}
total_score = 0
for score in grades.values():
    total_score += score

average = total_score/len(grades)
print("class average=",total_score)

print("highest scorer=","alex= 97");