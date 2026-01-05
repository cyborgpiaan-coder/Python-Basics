print( ''' Welcome To Riaan s Cinema !
 The Avaible Movies Are -
 1. Avengers - 240 Ruppee-
 2. Demon Slayer - 450 Ruppes -
 ------3. Sonic 3 - 540 Ruppes --------- 
------- Press 1 For Avengers press 2 For Demon Slayer  Press 3 For Sonic 3 ------- ''')
User_Movie_Choice=int(input("Whats Your Choice : "))
User_Tickets=int(input("How Many Tickets Do You Want To Book: "))
if User_Movie_Choice == 1 :
    total = 240 * User_Tickets
    movie = "Avengers"
elif User_Movie_Choice == 2 :
    total = 450 * User_Tickets
    movie = "Demon Slayer"
elif User_Movie_Choice == 3 :
    total = 540 * User_Tickets
    movie = "Sonic 3"
else:
    total = 0
    movie = "NOTHINGGGGGG"
    print("INVAILD CHOICEEEE THEY ARE ONLY THREE CHOICES ")
print("Your Total Bill Is", total ,"Ruppes")
print(" Your Movie Is", movie)