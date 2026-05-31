from predict import predict_fault

print("Test 1:", predict_fault(400, 50, 60, 700))   # Normal
print("Test 2:", predict_fault(400, 50, 75, 860))   # Warning
print("Test 3:", predict_fault(400, 50, 90, 950))   # Critical