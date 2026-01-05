spongebob_votes=0
squidward_votes=0
patrick_votes=0
user_vote1=input("Who do you vote for spongebob,squidward or patrick?")
user_vote2=input("Who do you vote for spongebob,squidward or patrick?")
user_vote3=input("Who do you vote for spongebob,squidward or patrick?")
user_vote4=input("Who do you vote for spongebob,squidward or patrick?")
user_vote5=input("Who do you vote for spongebob,squidward or patrick?")
user_vote6=input("Who do you vote for spongebob,squidward or patrick?")
if user_vote1=="spongebob":
    spongebob_votes +=1
elif user_vote1=="squidward" :
    squidward_votes +=1
elif user_vote1=="patrick" :
    patrick_votes +=1
if user_vote2=="spongebob":
    spongebob_votes +=1
elif user_vote2=="squidward" :
    squidward_votes +=1
elif user_vote2=="patrick" :
    patrick_votes +=1
if user_vote3=="spongebob":
    spongebob_votes +=1
elif user_vote3=="squidward" :
    squidward_votes +=1
elif user_vote3=="patrick" :
    patrick_votes +=1
if user_vote4=="spongebob":
    spongebob_votes +=1
elif user_vote4=="squidward" :
    squidward_votes +=1
elif user_vote4=="patrick" :
    patrick_votes +=1
if user_vote5=="spongebob":
    spongebob_votes +=1
elif user_vote5=="squidward" :
    squidward_votes +=1
elif user_vote5=="patrick" :
    patrick_votes +=1
if user_vote6=="spongebob":
    spongebob_votes +=1
elif user_vote6=="squidward" :
    squidward_votes +=1
elif user_vote6=="patrick" :
    patrick_votes +=1
if (spongebob_votes > squidward_votes) and (spongebob_votes > patrick_votes):
    print ("Spongebob has the most votes")
elif (patrick_votes > spongebob_votes) and (patrick_votes > squidward_votes):
    print("Patrick has the most votes")
else:
    print ("Squidward has the most votes") 