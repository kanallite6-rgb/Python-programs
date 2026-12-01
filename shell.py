while True:
 ump  =  input("Ump:    ")
 if  ump  ==  "ls":
   print("home user")
 elif ump == "home":
   print("hello.txt")
 elif ump == "hello.txt":
   print("this is A test text file")
 elif ump == "user":
   print(". ..")
 elif ump == "uname":
   print ("Phyton bare metal kernel v0.01")
 elif ump == "LED on":
   print("LED automaticly close in 5 seconds")
 elif ump == "who created this kernel?":
   print("12 year Old Child")
 elif ump == "help":
   print("ls exit uname LED on who created this kernel?")
 elif ump == "exit":
   print ("Shutting down...")
   break
 else:
   print("Command not found")
