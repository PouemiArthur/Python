print("PJrChatBot~")

intro = input("Hi! I am PJrChatBot, what's your name?: ")
print(f"hello {intro}, nice to meet you")
b = "PJrChatBot~"

while True:
  greet = input(f"{b} how are you doing?:") 
  if greet in ["i am fine", "doing ok", "feeling great", "great", "doing good", "fine", "ok", "good"]:
   print(b, f"glad you are thriving {intro}")
   break
  elif greet in ["i am not fine", "not doing ok", "not feeling great", "not great", "not doing good", "not fine", "not ok", "not good", "bad"]:
   print(b, "sad to hear, hopefully I can do something to improve that")
   break
  else:
   print(b, "I don't quite understand")


while True:
   ask = input(f"{b}what do you want to say or ask me?: ")
   if ask.lower() in ["who are you", "who are you?"]:
       print(b, "as I said in the introduction, my name is PJrChatBot and I am  a chat bot still in development")
   elif ask.lower() in ["what do you do?", "what do you do", "what are you used for", "what are you used for?", "what can you do", "what can you do for me"]:
       print(b, "there is no nothing specific I am used for or do. but here are a few; car brand guessing game, car quiz and basic calculator")
   elif ask.lower() in ["who made you", "who made you?", "your origin?", "your origin"]:
       print(b, "I was developed by pouemi arthur in buea, cameroon")
   elif ask.lower() in ["name some brands", "list popular companies", "what are some popular brands", "name a few popular brands", "names of popular brands"]:
       print(b, "apple, microsoft, coca cola, tesla, ferrari.....")
   elif ask.lower() in ["how are you", "how are you doing"]:
       print(f"I am doing great!")
       ans = input(f"and what about you {intro}?:")
       if ans.lower() in ["i am fine", "doing ok", "feeling great", "great", "doing good", "fine", "ok", "good"]:
          print(b, f"great to hear you are thriving {intro}")
       elif ans.lower() in ["i am not fine", "not doing ok", "not feeling great", "not great", "not doing good", "not fine", "not ok", "not good", "bad"]:
          print(b, "sad to hear, hopefully I can do something to improve that")
       else:
          print(b, "I don't quite understand")
   elif ask.lower() in ["can you solve maths", "can you do maths", "basic calculator", "calculator"]:
       print(b, "sure I can do basic arithmetic")
       print("press letter m for multiplication, a for addition, s for subtraction, d for division, e for exponention, r for sqaure root and press enter")
       selector = input("enter letter for operation: ")
       if  selector == "m":
         selected = int(input("enter a first number: "))
         print("*")
         secselected = int(input("enter a second number: "))
         print(selected * secselected)
       elif  selector == "a":
         selected = int(input("enter a first number: "))
         print("+")
         secselected = int(input("enter a second number: "))
         print(selected + secselected)
       elif  selector == "s":
         selected = int(input("enter a first number: "))
         print("-")
         secselected = int(input("enter a second number: "))
         print(selected - secselected)
       elif  selector == "d":
         selected = int(input("enter a first number: "))
         print("/")
         secselected = int(input("enter a second number: "))
         print(selected / secselected)
       elif  selector == "e":
         selected = int(input("enter base: "))
         print("^")
         secselected = int(input("enter exponent: "))
         print(selected ** secselected)      
       elif  selector == "r":
         selected = int(input("enter a number:"))
         print(selected ** 0.5)
       else:
         print("select the right letter for operation")
   elif ask.lower() in ["i want to play a game", "let us play a game", "car brand guessing game", "guessing game", "game"]:
     print(b, "sure this a carbrand guessing game")
     import random

     brands = ["Porsche", "Ferrari", "Mclaren", "Lamborghini", "Aston Martin", "Maserati", "Rolls royce", "Bentley", "Pagani", "Bugatti"]


     secret_brands = random.choice(brands)
     guesses = 0
     maxguesses = 8

     print("welcome to the car brand guessing game!")
     print("choose between Porsche, Ferrari, Mclaren, Lamborghini, Aston Martin, Maserati, Rolls royce, Bentley, Pagani, Bugatti.")
    
     while guesses < maxguesses:
      guess = input("Guess the car brand:")
      guesses += 1

      if guess.lower() in [b.lower() for b in brands] and guess.lower() != secret_brands.lower():
         print("Try Again!")
      elif guess.lower() not in [b.lower() for b in brands]:
         print("the car brand you selected is not part of the list. Try again")
         pass
      else:
          print(f"congratulations! you got the car brand in {guesses} attempts!")
          break
     else:
       print("you reached the max amount of guesses")

   elif ask.lower() in ["give me an excercise", "i want an exercise", "give me a quiz", "quiz", "car quiz"]:
       print("welcome to the exotic car quizz, test your car knowledge. select a, b, c or d.")

       print("1) which country does koenigsegg originate from.")
       print("a.italy b.uk c.sweden d.germany")
       guesses = 0
       while True:
         answer1 = input("select your answer:")
         if answer1 not in ["a", "b", "c", "d"]:
              print("select a valid letter!")
         elif answer1 == "c":
            print("correct. koenigsegg originates from sweden")
            guesses += 1
            break
         elif answer1 in ["a", "b", "d"]:
            print("wrong. koenigsegg originates from sweden, the answer is c")
            break


       print("2) which car maker produces the artura.")
       print("a.ferrari b.mclaren c.maserati d.aston martin")
       while True:
         answer2 = input("select your answer:")
         if answer2 not in ["a", "b", "c", "d"]:
             print("select a valid letter!")
         elif answer2 == "b":
             print("correct. mclaren produces the artura")
             guesses += 1
             break
         elif answer2 in ["a", "c", "d"]:
             print("wrong. mclaren produces the artura, the answer is b")
             break
      

       print("3)how many hp does the porsche 911 turbo s make.")
       print("a.470 b.780 c.500 d.650")
       while True:
         answer3 = input("select your answer:")
         if answer3 not in ["a", "b", "c", "d"]:
             print("select a valid letter!")
         elif answer3 == "d":
             print("correct. the 911 turbo s has 650 hp")
             guesses += 1
             break
         elif answer3 in ["a", "b", "c"]:
            print("wrong. the 911 turbo s has 650 hp, the answer is d")
            break

       print("4)in which year did bugatti start producing the chiron.")
       print("a.2016 b.2019 c.2012 d.2008")
       while True:
         answer4 = input("select your answer:")
         if answer4 not in ["a", "b", "c", "d"]:
            print("select a valid letter!")
         elif answer4 == "a":
            print("correct. bugatti chiron production started in 2016")
            guesses += 1
            break
         elif answer4 in ["b", "c", "d"]:
            print("wrong. bugatti started the production of the chiron in 2017, the answer is a")
            break

       print("5)what is the name of the lamgorghini aventador's last model.")
       print("a.pirelli edition b.sv c.ultima d.svj")
       while True:
         answer5 = input("select your answer:")
         if answer5 not in ["a", "b", "c", "d"]:
            print("select a valid letter!")
         elif answer5 == "c":
            print("correct. the ultima was the last lamborghini aventador")
            guesses += 1
            break
         elif answer5 in ["b", "c", "d"]:
            print("wrong. the ultima was the last lamborghini aventador the answer is c")
            break
   
       if guesses in range(3, 5):
           print(f"you passed. your score: {guesses}/5")
       elif guesses == 5:
           print(f"Perfection!. your score: {guesses}/5")
       else:
           print(f"you failed. your score: {guesses}/5")

   elif ask.lower() in ["thank you", "thanks", "you are helpful"]:
       print(b, f"I am gald I could help, {intro}")
   else:
       print(b, "sorry, I do not quite understand")
   
   
       

   
