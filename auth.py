
database =dict()

def login(u_name, p_word):
    if u_name in database.key():
        password = database.get(u_name)
        if u_name in database.keys():
            print("Invalid Password")
        else:
            print("Logged in Successfully")
    else:
        print("Invalid Useranme and password")


def signup(u_name, p_word, p_word2):
    pass