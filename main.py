# Libraries
import random

# Introduction
print("Welcome To Atlas Ai chatbot!")
print("How can I assist you today?")
user_input = input("You: ")

# Data
a = [ "Hello", "Hi there!", "How are you?", "I am doing well, thank you!", "What is your name?", "My name is Atlas.", "What can you do?", "I can chat with you and learn new things!"]

write = open("/home/dhruv/Desktop/DHRUV/Codings/Python/Projects/AI_/class1_A1/data.txt", "w")
for line in a:
    write.write(line + "\n")
write.close()


while True:
    for i in a[0::2]:  # every first element
        if user_input.lower().strip("?") in [i.lower().strip("?")]:  # every second element
            response = random.choice(a[a.index(user_input.capitalize()) + 1])
            print("Atlas: " + response)
            print(a)
            break
        else:
            ans = input("I am sorry I don,t now the answer to that. Can you teach me? \n You:")
            a.append(user_input)
            a.append([ans])
            break

    user_input = input("You: ")
