def encrypt(sttr, enkey) :
    return enkey.join(sttr)

def decrypt(sttr, enkey) :
    return sttr.split(enkey)

def palindrome(string) :
    length = len(string)
    mid = int(length/2)
    rev = -1
    for a in range(mid) :
        if string[a] == string[rev] :
            a += 1
            rev -= 1
        else :
            print(string, "not a palindrome")
            break
    else :
        print(string, "Is a Palindrome")



mainstring = input("Enter main string : ")
encryptstr = input("Enter encryption string : ")
enstr = encrypt(mainstring, encryptstr)
delst = decrypt(enstr, encryptstr)

destr = "".join(delst)
print("The encrypted string is  : ", enstr)
print("String after decryption is : ", destr)

string = input("Enter a string to find if Palindrome : ")
palindrome(string)
