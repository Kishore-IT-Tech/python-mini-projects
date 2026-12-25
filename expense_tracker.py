import json, os
FILE="expenses.json"
def load():
    return json.load(open(FILE)) if os.path.exists(FILE) else []
def save(data): json.dump(data, open(FILE,"w"), indent=2)
def add(amount, note):
    data=load(); data.append({"amount":amount,"note":note}); save(data)
def total(): return sum(x["amount"] for x in load())
if __name__=="__main__":
    while True:
        c=input("1 Add  2 List  3 Total  4 Exit: ")
        if c=="1": add(float(input("Amount: ")), input("Note: "))
        elif c=="2": [print(x) for x in load()]
        elif c=="3": print("Total:", total())
        else: break
