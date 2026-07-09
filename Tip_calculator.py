bill_total = 2000      
people = 6             
friends = ["selam", "slemon", "Sara", "alem", "eldana", "yonas"]
def split_bill(total, people, tip_rate=0.10):
    tip = total * tip_rate
    total_bill = total + tip
    share = total_bill / people
    return share
each_person = split_bill(bill_total, people)
print("TeleBirr Tip Calculator")
print(f"Original Bill: {bill_total} ETB")
print("Tip Rate: 10%")
print()
for friend in friends:
    print(f"{friend} should pay {each_person:.2f} ETB")