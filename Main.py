# Simple AI Student Score Predictor

print("AI Student Score Predictor")

hours = float(input("Enter study hours: "))

if hours < 2:
    print("Predicted result: Fail")
elif hours < 5:
    print("Predicted result: Pass")
else:
    print("Predicted result: Excellent")
