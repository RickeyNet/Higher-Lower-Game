import random
from art import logo, vs
from game_data import data

def format_data(account):
    """Takes the data and prints the formatted data"""
    account_name = account["name"]
    account_desc = account["description"]
    account_country = account["country"]
    return f"{account_name}, a {account_desc}, from {account_country}"

def compare(u_answer, option_a, option_b):
    if option_a < option_b:
        return u_answer == "a"
    else:
        return u_answer == "b"
print(logo)
ran_account2 = random.choice(data)
player_score = 0
correct = True

while correct:
    """This is the portion that makes up the visual game displaying the choices and asking for an input."""
    ran_account1 = ran_account2
    ran_account2 = random.choice(data)

    print(f"Compare A: {format_data(ran_account1)}.")
    print(vs)
    print(f"Compare B: {format_data(ran_account2)}")

    guess = input(" Who has more followers? Type 'A' or 'B': ").lower()

    follower_a = ran_account1['follower_count']
    follower_b = ran_account2['follower_count']

    calculation = compare(guess, follower_a, follower_b)

    print("\n" * 20)
    print(logo)
    if calculation:
        player_score += 1
        print(f"You got it right your score is: {player_score}.")

    else:
        correct = False
        print(f"you lost, final score was: {player_score}.")







