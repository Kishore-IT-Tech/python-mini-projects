tasks=[]
while True:
    c=input("1 Add  2 List  3 Done  4 Exit: ")
    if c=="1": tasks.append(input("Task: "))
    elif c=="2": [print(i+1,t) for i,t in enumerate(tasks)]
    elif c=="3": tasks.pop(int(input("Number: "))-1)
    else: break
