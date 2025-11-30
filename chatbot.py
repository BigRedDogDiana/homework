print ("Hello! I'm a chatbot to help you with your shopping!")
print ("First, however, what is your name?")

my_name = input ()

print ("Nice to meet you" + my_name + "!")
print ("What are you looking to buy today? Food, clothing or other?")

answer = input()
if answer.lower() == "food":
       print ("Food, this provides energy and is essential for good health")
       print ("What area of food would you like?")
       print ("Frozen")
       print ("Produce")
       print ("Snacks")
       print ("Dairy")
       print ("Bakery")

    answer = input()
    if answer.lower() == "frozen":
        print ("Frozen food includes microwave dinners, frozen vegetables and some desserts!")
        print ("What would you like? Microwave dinner, frozen vegetables or dessert?")

       answer = input()
       if answer.lower()== "microwave dinner", "microwave dinners":
            print ("Microwave dinners! These are great for a quick and easy dinner!")
            print ("Which microwave dinner would you like?")
            print ('"Sausage and mash", £')
            print ('"Lasagna", £')
            print ('"Pizza", £')

            answer = input()
            if answer.lower() == "sausage and mash":
                print ("Great choice! £ added to cart.")
   
            if answer.lower() == "lasagna":
                print ("Great choice! £ added to cart.")

            if answer.lower() == "pizza":
                print ("Great choice! £ added to cart")

            else:
                print("Sorry, thats not a valid answer")

        if answer.lower() == "dessert":
            print ("Dessert! Very tasty, filled with delicious sugars, don't eat too much though or you'll be sick!")
            print ("What dessert would you like?")
            print ("2x "Lava cake", £")
            print ("1 pint of "ice cream", £")
            print (" 1 plate of "tiramisu", £")

            answer = input()
            if answer.lower() == "lava cake":
                print ("Great choice! £ added to cart.")
   
            if answer.lower() == "ice cream":
                print ("Great choice! £ added to cart.")

            if answer.lower() == "tiramisu":
                print ("Great choice! £ added to cart")

            else:
                print ("Sorry thats not a valid answer")


        if answer.lower() == "frozen vegetables":
            print ("Frozen veggies, they aren't fresh but still delicious when heated!")
            print ("What vegetable would you like?")
            print (' "Carrots", £')
            print (' "Peas", £')
            print (' "Coliflower", £')

            answer = input()
            if answer.lower() == "carrots":
                print("Great choice! £ added to cart.")
   
            if answer.lower() == "coliflower":
                print("Great choice! £ added to cart.")

            if answer.lower() == "peas":
                print("Great choice! £ added to cart")

                else:
                    print("Sorry thats not a valid answer")
         else:
             print ("Sorry thats not a valid answer")


