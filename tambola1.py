'''
create a project to like generate a lottery game kind of thing which will have a function which will generate a random ticket for the number of user input using random module and another user defined function which will verify the ticket 

so this game is kinda like tambola game and like at the last 
it should print who is the winnner
'''
import random as r
no_of_users = int(input("Enter the number of users playing the game: "))
def generate_ticket():
    numbers = r.sample(range(1, 51), 25)
    ticket = []
    index = 0
    for i in range(5):
        row = numbers[index:index+5]
        ticket.append(row)
        index += 5
    return ticket
def verify_ticket(ticket, winning_numbers):
    matched_numbers = []
    for row in ticket:
        for num in row:
            if num in winning_numbers:
                matched_numbers.append(num)
    return matched_numbers
winning_numbers = r.sample(range(1, 51), 10)
print("\nWinning numbers:", winning_numbers)
results = []
for user in range(no_of_users):
    print(f"\nUser {user + 1}:")
    ticket = generate_ticket()
    print("Your ticket:")
    for row in ticket:
        print(row)
    matched_numbers = verify_ticket(ticket, winning_numbers)
    match_count = len(matched_numbers)
    print("Matched numbers:", matched_numbers)
    print("Number of matches:", match_count)
    results.append(match_count)
max_match = max(results)
if results.count(max_match) > 1:
    print("\nIt's a tie between users:",[i+1 for i, v in enumerate(results) if v == max_match])
else:
    winner = results.index(max_match) + 1
    print(f"\n🎉 Winner is User {winner} with {max_match} matches!")