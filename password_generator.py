import random, string
def generate(length=14):
    chars=string.ascii_letters+string.digits+"!@#$%^&*"
    return "".join(random.choice(chars) for _ in range(length))
if __name__=="__main__": print(generate(int(input("Length: ") or 14)))
