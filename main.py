import json
import random
import string
from pathlib import Path

class bank:
    database = 'data.json'
    data = []
    try:
        if Path(database).exists:
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("no such file exists ")
    except Exception as err:
        print(f"An exception occur as {err}")
    
    @classmethod
    def update(cls):
        with open(bank.database, 'w') as fs:
            fs.write(json.dumps(bank.data))

    @classmethod
    def accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=3)
        spchar = random.choices("!@#$%^&*", k=1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)


    def CreateAccount(self):
        info = {
            "name": input("tell your name:- "),
            "age": int(input("tell your age:- ")),
            "email": input("tell your email address:- "),
            "pin": int(input("tell your 4 digit pin:- ")),
            "acc_no": bank.accountgenerate(),
            "balance": 0
        }
        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("sorry you cannot create your account.")
        else:
            print("account created successfully.")

            for i in info:
                print(f"{i} : {info[i]}")
            print("note down your account number.")

        bank.data.append(info)
        bank.update()


    def depositmoney(self):
        accountnum = input("tell your acc no:- ")
        pin = int(input("tell your pin:- "))

        userdata = [i for i in bank.data if i['acc_no'] == accountnum  and i['pin'] == pin]

        if userdata == False:
            print("Sorry no data found.")
        else:
            amount = int(input("how much you want to deposit:- "))
            if amount > 10000 or amount < 0:
                print("Sorry the amount is above 10000 to deposit.")
            else:
                userdata[0]['balance'] += amount
                bank.update()
                print("amount deposited successfully.")
    

    def withdrawmoney(self):
        accountnum = input("tell your acc no:- ")
        pin = int(input("tell your pin:- "))

        userdata = [i for i in bank.data if i['acc_no'] == accountnum  and i['pin'] == pin]

        if userdata == False:
            print("Sorry no data found.")
        else:
            amount = int(input("how much you want to withdraw:- "))
            if userdata[0]['balance'] < amount:
                print("Sorry you dont have enough money.")
            else:
                userdata[0]['balance'] -= amount
                bank.update()
                print("amount withdrawn successfully.")
    

    def showdetails(self):
        accountnum = input("tell your acc no:- ")
        pin = int(input("tell your pin:- "))

        userdata = [i for i in bank.data if i['acc_no'] == accountnum  and i['pin'] == pin]
        print("your informatiom are \n")
        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")


    def updatedetails(self):
        accountnum = input("tell your acc no:- ")
        pin = int(input("tell your pin:- "))

        userdata = [i for i in bank.data if i['acc_no'] == accountnum  and i['pin'] == pin]

        if userdata == False:
            print("user not found.")
        else:
            print("you cannot change your age, acc_no and balance")
            print("fill the details to change or leave it empty for no change.")

            newdata = {
                "name" : input("tell your new name or press enter to skip:- "),
                "email" : input("tell yout new email or press enter to skip:- "),
                "pin" : input("tell your new pin or press enter to skip:- "),
            }
            if newdata['name'] == "":
                newdata['name'] = userdata[0]['name']
            if newdata['email'] == "":
                newdata['email'] = userdata[0]['email']
            if newdata['pin'] == "":
                newdata['pin'] = userdata[0]['pin']
            
            newdata['age'] = userdata[0]['age']
            newdata['acc_no'] = userdata[0]['acc_no']
            newdata['balance'] = userdata[0]['balance']

            if type(newdata['pin']) == str:
                newdata['pin'] = int(newdata['pin'])


            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = newdata[i]
                
            bank.update()
            print("details updated successfully.")
    

    def delete(self):
        accountnum = input("tell your acc no:- ")
        pin = int(input("tell your pin:- "))

        userdata = [i for i in bank.data if i['acc_no'] == accountnum  and i['pin'] == pin]
        if userdata == False:
            print("user not found.")
        else:
            check = input("press y to delete youe account or press n ")
            if check == 'n' or check == 'N':
                pass
            else:
                index = bank.data.index(userdata[0])
                bank.data.pop(ndex)
                print("account deleted successfully")
                bank.update()


user=bank()

print("press 1 for creating the account ")
print("press 2 for depositing the money into account ")
print("press 3 for withdraw the money ")
print("press 4 for details ")
print("press 5 updating the details ")
print("press 6 for deleting the account ")

check = int(input("tell your response:- "))

if check == 1:
    user.CreateAccount()

if check == 2:
    user.depositmoney()

if check == 3:
    user.withdrawmoney()

if check == 4:
    user.showdetails()

if check == 5:
    user.updatedetails()

if check == 6:
    user.delete()
