# Write a Python Program that Takes a String and the Desired Number of Leading Zeros from the User 
# and Outputs the Input String, the Nonce Value for Which the Leading Zeros Puzzle Is Solved, 
# and the Corresponding Hash Generated
import hashlib
string=input("please enter a string:")
zero=int(input("number of zero:"))
Nonse=0
target='0'*zero

while True:

    string1=str(Nonse)+string
    hash_fun=hashlib.sha256(string1.encode()).hexdigest()
    
    if hash_fun.startswith(target):
        print("done")
        print("Nonse:",Nonse)
        print(f"Input string : {string}")
        print(f"Hash :{hash_fun}")
        break
    Nonse +=1