from ..Classes.User import User

def make_quote():
    """ Function to make user object """
    membership = None
    validated_input = False

    while validated_input == False:

        print("Are you an existing user?")
        print("YES / NO")
        print("--------------------------------")
        user_input = input()
    
        if user_input.lower() == "yes":
            while membership == None:
                print("Please enter your membership: \n")
                print("Bronze | Silver | Gold")
                user_input = input()
                if user_input.lower().strip() == "bronze" or user_input.lower().strip() == "silver" or user_input.lower().strip() == "gold":
                    membership = user_input
                else:
                    print("Please enter a valid selection")

            validated_input = True
            return User(membership=membership.lower().strip())
        elif user_input.lower() == "no":
            return User(membership=None)
        else:
            pass