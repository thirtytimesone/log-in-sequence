import json
import time
import re
import sys

def database_hotline():
    with open("database.json", "r") as f:
        database = json.load(f)
        StaySignedIn = database["preferences"]["staysignedin"]
        return StaySignedIn

def the_respawn_sequence():
    retry = input(f"\nWould you like to try again? ( Yes, No ) : ")
    if retry == "No":
        sys.exit(101)
    if retry == "Yes":
        return False
    else:
        return False

def pre_login_sequence():
    value, user = the_login_sequence()
    if value is False:
        pre_login_sequence()
    if value is True:
        time.sleep(1)
        the_interior(user)

def mid_login_sequence():
    print("\n +Log in+\n")
    name = input(f"Name : ")
    password = input(f"Password : ")
    time.sleep(1)
    print(f"\nchecking database...")
    time.sleep(1)
    print(f"\nchecking if {name} and {password} match...")
    time.sleep(1)
    return name, password

def the_login_sequence():

    with open("database.json", "r") as f:
        database = json.load(f)
        stay_signed_in = database["preferences"]["staysignedin"]
    if stay_signed_in == True:
        name = database["saved_user"]["username"]
        if name:
            print(f"\n + logging in as {name}")
        else:
            print(f"\n no username found\n\n returning to login screen")
            name, password = mid_login_sequence()
        password = database["saved_user"]["password"]
        if password:
            print(f"\n + password found")
        else:
            print(f"\n no password found\n\n returning to login screen")
            name, password = mid_login_sequence()
    else:
        name, password = mid_login_sequence()

    try:
        database_username = database["cloud quantum database in orbit"][f"{name}"]
    except KeyError:
        time.sleep(1)
        retry = input(f"\n {name} is an invalid username \n\nWould you like to try again? ( Yes, No ) : ")
        if retry == "No":
            sys.exit(101)
        if retry == "Yes":
            return False, None
        else:
            return False, None
    time.sleep(1)
    print(f"\n username found")
    try:
        database_password = database['cloud quantum database in orbit'][f"{name}"]
        if password == database_password:
            time.sleep(1)
            print("\n password match")
        else:
            retry = input(f"\n incorrect password\n\nWould you like to try again? ( Yes, No ) : ")
            if retry == "No":
                sys.exit(101)
            if retry == "Yes":
                return False, None
            else:
                return False, None
    except KeyError:
        retry = input(f"\n invalid password\n\nWould you like to try again? ( Yes, No ) : ")
        if retry == "No":
            sys.exit(101)
        if retry == "Yes":
            return False, None
        else:
            return False, None
    if not stay_signed_in:
        ssi = input(f"\n stay signed in? ( Yes, No ) : ")
        if ssi == "No":
            database["preferences"]["staysignedin"] = False
            database["saved_user"]["username"] = None
            database["saved_user"]["password"] = None
        elif ssi == "Yes":
            database["preferences"]["staysignedin"] = True
            database["saved_user"]["username"] = name
            database["saved_user"]["password"] = password
        else:
            time.sleep(1)
            print("\n I'll assume No")

    with open("database.json", "w") as f:
        json.dump(database, f, indent=2)
    return True, name

def preferences_sequence():
    StaySignedIn  = database_hotline()
    if StaySignedIn == True:
        print(f"{StaySignedIn} : staying logged in")
    if StaySignedIn == False:
        pass
    if StaySignedIn is None:
        response = input(f"would you like to stay logged in?")

def the_interior(username):
    print(f"\n +++ \n logged in as {username} ")
    print(f"\n [character]\n [items]\n [upgrades]\n [start run]\n [log out]\n +++")
    response = input(f"select an option : ")
    if response == "character":
        print("nan")
        #character_menu()
    if response == "log out":
        with open("database.json", "r") as f:
            database = json.load(f)
            database["preferences"]["staysignedin"] = False
        with open("database.json", "w") as f:
            json.dump(database, f, indent=2)
        pre_login_sequence()
    else:
        print("not yet implemented")
        the_interior()

def main():
    print("starting...")
    input(f"\n it's like journaling, yeah. \n\n but also made a log in sequence")
    input(f"\n practicing functions inside of functions")
    # preference_checks()
    time.sleep(1)
    pre_login_sequence()

if __name__== "__main__":
    main()
