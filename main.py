model_name=input("Enter your Model Name:")
input_token=int(input("Enter your input token:"))
output_token=int(input("Enter your output token:"))

input_cost=(input_token /1_000_000)*0.15
output_cost=(output_token /1_000_000)*0.60
total_cost=input_cost + output_cost

print(f"Model: {model_name}.")
print(f"Total cost:{total_cost:.2f}")