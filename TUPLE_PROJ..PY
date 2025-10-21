#########  PROJECT   ##########
## super MARKET  ###
#Reqiurments: ask name 
#press 1 for list of items,,press 2 for exit
NAME=input("Enter your name:")
list='''
rice   RS 10/KG
Sugar  RS 20/KG
Oil    RS 30/KG
wheat  RS 40/KG          #multipal lines comment
butter RS 50/KG  '''

price=0
priceliwst=[]
tatalprice=0
ilist=[]
qlist=[]
plist=[]

items={"rice":10,"Sugar":20,"Oil":30,"Wheat":40,"Butter":50}
while True:
    print("Welcome to super market",NAME)
    print("Press 1 for list of items")
    print("Press 2 for exit")
    choice=int(input("Enter your choice:"))
    if choice==1:
        print(list)
        item=input("Enter the item you want:")
        if item in items:
            quantity=int(input("Enter the quantity:"))
            price=items[item]*quantity
            tatalprice+=price
            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)
        else:
            print("Item not available")
    elif choice==2:
        print("Thank you for visiting!")
        break
    else:
        print("Invalid choice, please try again.")