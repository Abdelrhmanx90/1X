import os
import time
def  clear():
  os.system('cls' if os.name=='nt' else 'clear')
def display_member(member):
   print(f" first name: {member.firest_name}")
   print(f" last name: {member.last_name}")
   print(f" Id : {member.Id}")
   print(f"  stats: {member.stats}")
   print("-----------------------")
class User:
  def __init__(self,first_name,last_name,Id, stats):
    self.firest_name=first_name
    self.last_name=last_name
    self.Id =Id
    self.stats=stats
user={}
print("""Welcome to user management.
      
      """)
while True:
  choose = int(input("""
1- add new member 
2- display all members 
3- search a member 
4- exit 


enter your choice: 
 """))
  clear()
  if choose ==1:

    first_name=input("enter a first_name: ")
    last_name =input("enter a last name: ")
    Id=input("enter a Id :  ")
    #password =   input("enter a password: ")
    stats=input("enter a stats (active/inactive) : ")
    new_user=User(first_name,last_name, Id, stats)
    user[Id]=new_user
    print(" success!")
    time.sleep(3)
    clear()

  elif choose ==2:
    clear()
    print(" displaying all members...")
    time.sleep(5)
    if not user:
      print(" There is no user currently!")
    else:
      for i, (Id, usr) in enumerate(user.items(), 1):
        print(f"\n===  {i} ===")
        print(f" first name: {usr.firest_name}")
        print(f" last name: {usr.last_name}")
        print(f" Id: {usr.Id}")
        print(f" stats: {usr.stats}")
        print("---------------------")

    input("\n press Enter to come back...")
    time.sleep(5)
    clear()
  elif choose ==4:
    print(" ok, please wait...")
    time.sleep(7)
    
    clear()
    print(" Done")
    break
    #print(" Done ")
  elif choose==3:
    print("""
    1- membership Id 
    2- Firest name
    3- membership stats 
    
    """)
    search=int(input("choose a namber: "))
    if search==1:
      chooses=int(input("enter a Id : "))
      if search in user:
        member=user[search]
      chooses=input("enter a Id : ")
      if chooses in user:
        member=user[chooses]
        display_member(member)
      else:
        print("please enter a correct Id")
        clear()
    elif search==2:
      choose2=input("enter a first_name: ")
      found = False
      for user_id, member in user.items():
        if member.firest_name.lower() == choose2.lower():
          display_member(member)
          found = True
      if not found:
        print(" no found member has this name !")
      input("\nPress Enter to continue...")
      clear()
    elif search==3:
      choose3=input(" enter a stats:  ")
      found = False
      for user_id, member in user.items():
        if member.stats.lower() == choose3.lower():
          display_member(member)
          found = True
      if not found:
        print("no found member has stats !")
      input("\nPress Enter to continue...")
      clear()
    else: 
      print("invalid choice, please enter a correct number")
  else: 
    print(" invalid choice! please enter a correct number. ")
    time.sleep(5)
    clear()