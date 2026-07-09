# Variables
bill_total = 1000      # Total restaurant bill in ETB
people = 6             # Number of people

# List of friends
friends = ["selam", "slemon", "Sara", "alem", "eldana", "yonas"]

# Function to calculate each person's share
def split_bill(total, people, tip_rate=0.10):
    tip = total * tip_rate
    total_bill = total + tip
    share = total_bill / people
    return share

# Call the function
each_person = split_bill(bill_total, people)

# Print the result
print("TeleBirr Tip Calculator")
print("-----------------------")
print(f"Original Bill: {bill_total} ETB")
print("Tip Rate: 10%")
print()

# Loop through the list of friends
for friend in friends:
    print(f"{friend} should pay {each_person:.2f} ETB")