# tell the user to input a sentences
# replace the spaces with dots "..."

words = input("enter a sentence: ")

def seperat_by_dot(words):
   words = words.split()
   dot = "...".join(words)
   print(dot)


seperat_by_dot(words)  
