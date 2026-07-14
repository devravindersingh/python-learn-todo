today_date = input("Enter todays's date (YYYY-MM-DD): ")
mood = input("How do you rate your mood today from 1 to 10? ")
thoughts = input("Let your thoughts flow: \n")

with open(f"../bonus/journal/{today_date}.txt", "w") as file:
    file.write(mood + "\n")
    file.write(thoughts + 2 * "\n")