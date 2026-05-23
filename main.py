import time

# Get user choices
team = input("What team would you like to select? ")
opponent = input("What opponent would you like to select? ")

if team == "Barcelona":
    print("You've selected Barcelona")
elif team == "Athletico Madrid":
    print("You've selected Athletico Madrid")
else:
    print("You've selected another team")

# Check opponent selection
if opponent == "Real Madrid":
    print("You've selected Real Madrid as your opponent")
else:
    print("You've selected PSG as your opponent")
    
    # Simulating a percentage loading effect over 3 seconds
    for percentage in range(1, 101):
        print(f"Loading... {percentage}%", end="\r")
        time.sleep(0.03)  # Short pause for visual effect
    print("\nLoading complete!")