import os
print("Welcome to the secret auction program.")
bids = []
def new_bid(name, bid):
    bid_info = {
        "bidder": name,
        "bid": bid,
    }
    bids.append(bid_info)
new_bidder = True
while new_bidder:

    name_input = input("What is your name?: ")
    while name_input == "" or name_input.isspace():
        print("Bad input!")
        name_input = input("What is your name?: ")
    bid_input = input("What is your bid?: $")
    while bid_input == "" or bid_input.isspace() or not bid_input.isdecimal():
        print("Bad input!")
        bid_input = input("What is your bid?: $")
    bid_input = int(bid_input)
    new_bid(name_input, bid_input)

    os.system("cls")
    rerun = input("Are there any other bidders? Type 'yes' or 'no'.\n").lower()
    if not rerun == "yes" and rerun == "y":
        new_bidder = False
max_bid = [{
    "bid": 0
},]
for bid in bids:
    if not bid["bid"] == 0:
        if bid["bid"] > max_bid[0]["bid"]:
            max_bid.clear()
            max_bid.append(bid)
        elif bid["bid"] == max_bid[0]["bid"]:
            max_bid.append(bid)
if max_bid[0]["bid"] == 0:
    print("There were no bidders...")
else:
    if len(max_bid) == 1:
        print(f"The winner is {max_bid[0]["bidder"]}.\n"
              f"bid: {max_bid[0]["bid"]}$!")
    elif len(max_bid) > 1:
        print(f"The winners are:")
        for bid in max_bid:
            print(f"{bid["bidder"]} bidding ${bid["bid"]}")
