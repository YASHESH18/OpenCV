import mediapipe as mp

print(mp.__file__)
print(mp.__version__)

try:
    print(mp.solutions)
except Exception as e:
    print("Error:", e)