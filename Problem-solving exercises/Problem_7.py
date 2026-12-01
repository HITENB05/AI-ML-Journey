scores = {
    "Virat " : 90,
    "Rohit ": 89,
    "Dhoni ": 76,
    "Hardik ": 89,
    "Bhumra ": 34,
}

mx_score = 0
for score in scores:
    if scores[score]> mx_score:
        mx_score = scores[score]
        mx_scorer = score
print(mx_scorer,mx_score)        