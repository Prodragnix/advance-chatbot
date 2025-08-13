import random
#greeting the user
print('Hello I am Codingal AI bot. What is your name?')
#get user input
name=input()
#respond to the user's name
print(f'Nice to meet you, {name}.')
birth=input(f'What is your date of birth, {name}?\n')
nation=input('What nationality are you...It can be the one on your passport or your place of birth, or both!\n')

#ask a question
mood=input('How are you feeling today? Good or bad?\n').lower()
#use condition statements to respond based on input
if mood=='good':
    print(random.choice(['I am very happy to hear that.','Hope you continue feeling that way.']))
elif mood=='bad':
    print('I am sorry to hear that. Hope things get better soon...wanna hear a joke? (y/n)')
    x=input()
    if x=='y':
        print(random.choice(['I tried to make small talk with an ice cube.\nIt gave me the cold shoulder.',"I told my computer I needed a break... Now it won’t stop sending me vacation ads.","I told my shoes I’m tired. They said, “We’ve been carrying you for years.”","I told my brain to chill. It started overthinking about how to relax."]))
    elif x=='n':
        print('Oh ok...tell me what happened only if you want to.')
else:
     print('I am sorry, I do not understand that.')
hobby=input('What is your hobby, or just anything you enjoy doing?\n')
print("\nWOW! You have a good hobby.\n")
user=input('\nTell me how you do it.\n' )
print('Nice!')
animal=input('Talking about favourites, what is your favorite animal?\n')
user=input(f'Why do you like {animal} so much?\n')
print('That is a valid reason!')
colour=input("What's your favorite colour?\n")
print('Nice choice!')
dict=f'''Name = {name}
      Date of birth = {birth}
      Nationality = {nation}
      Hobby = {hobby}
      Favourite animal = {animal}
      Favourite colour = colour'''
print('\nHere is a joke...\n\n')
print(random.choice(['I tried to make small talk with an ice cube.\nIt gave me the cold shoulder.',"I told my computer I needed a break... Now it won’t stop sending me vacation ads.","I told my shoes I’m tired. They said, “We’ve been carrying you for years.”","I told my brain to chill. It started overthinking about how to relax."]))
print(f'\nIt was nice chatting with you {name}.')
print('\n\nFactfile\n',dict)
