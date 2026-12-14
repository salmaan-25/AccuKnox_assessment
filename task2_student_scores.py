import matplotlib.pyplot as plt
import requests

# own mock api created and used here.
API_URL = "https://69e26a75b1cb62b9f31834c1.mockapi.io/student_scores/apihitter"

response = requests.get(API_URL, timeout=15)
if response.status_code != 200:
    print("Failed to fetch student scores:", response.status_code)
    raise SystemExit(1)

students = response.json()

names = []
scores = []
for student in students:
    names.append(student["name"])
    scores.append(float(student["score"]))

average_score = sum(scores) / len(scores)
print(f"Average Score: {average_score:.2f}")

# Plot a bar chart of scores with an average line
plt.bar(names, scores, color="steelblue")
plt.axhline(average_score, color="red", linestyle="--", label=f"Average ({average_score:.2f})")
plt.title("Student Test Scores")
plt.xlabel("Student")
plt.ylabel("Score")
plt.legend()
plt.tight_layout()
plt.savefig("student_scores.png")
plt.show()
