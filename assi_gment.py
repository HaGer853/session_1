customers = ["Ahmed", "Sara", "Omar", "Mona","Ali", "Nour", "Youssef", "Hana","Khaled", "Mariam", "Hassan", "Laila"]
scores = [91, 45, 78, 66, 88, 30, 72, 95, 51, 60, 84, 39]   
risk_levels = []
for name,score in zip(customers,scores):
   if score >= 85:
       risk_levels.append("high")
   elif score >=60:
        risk_levels.append("medium")
   else :
        risk_levels.append("low")
high_risk = 0
medium_risk = 0 
low_risk = 0
total = 0
for score,risk in zip(scores,risk_levels):
    total += score
  
    if risk == "high":
        high_risk += 1
    elif risk == "medium":
        medium_risk +=  1
    else:
        low_risk +=  1
average = total / len(scores)  

average = total / len(scores)                       
best_score = scores[0]
worst_score = scores[0]

for score in scores: 
   if score <best_score:
      best_score = score
     
   if score > worst_score:
      worst_score = score
def report():

    print("\n========== CUSTOMER RISK REPORT ==========")

    print("Name", end="    ")
    print("Score", end="    ")
    print("Risk")

    print("------------------------------------------")

    for name, score, risk in zip(customers, scores, risk_levels):
        print(name, end="   ")
        print(score, end="   ")
        print(risk)

    print("\n=============== SUMMARY ================")

    print("High Risk:", high_risk)
    print("Medium Risk:", medium_risk)
    print("Low Risk:", low_risk)

    print("Average Score:", format(average, ".2f"))

    print("Best Customer:", customers[best_score], end=" ")
    print("(", scores[best_score], ")")

    print("Worst Customer:", customers[worst_score], end=" ")
    print("(", scores[worst_score], ")")


while True:

    print("\n========== MENU ==========")
    print("1. Show All Customers")
    print("2. Search for a Customer")
    print("0. Exit")
    print("==========================")

    choice = input("Enter your choice: ")

    if choice == "1":
        report()

    elif choice == "2":

        search_name = input("Enter customer name: ")

        found = False

        for name, score, risk in zip(customers, scores, risk_levels):

            if name.lower() == search_name.lower():

                print("Name:", name)
                print("Score:", score)
                print("Risk:", risk)

                found = True
                break

        if found == False:
            print("Customer not found!")

    elif choice == "0":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")

