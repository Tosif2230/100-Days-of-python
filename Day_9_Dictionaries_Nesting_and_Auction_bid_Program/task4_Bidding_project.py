logo = r'''
                         ___________
                         \         /
                          )_______(
                          |"""""""|_.-._,.---------.,_.-._
                          |       | | |               | | ''-.
                          |       |_| |_             _| |_..-'
                          |_______| '-' `'---------'` '-'
                          )"""""""(
                         /_________\\
                       .-------------.
                      /_______________\\
'''

print(logo)


def highest_bidder(bidding_dict):
    highest_bid = 0
    winner = ""

    for bidder in bidding_dict:
        bid_amount = bidding_dict[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder
    print(f"The winner is {winner} with a bid of ${highest_bid}.")


bidders = {}
continue_bidding = True

while continue_bidding:
    name = input("What is your name?: ")
    bidAmount = int(input("What is your bid: $ "))
    bidders[name] = bidAmount
    should_continue = input("Are there any other bidders? type 'yes' or 'no'.\n").lower()
    if should_continue == "no":
        continue_bidding = False
        highest_bidder(bidders)
    elif should_continue == "yes":
        print("\n" * 20)
