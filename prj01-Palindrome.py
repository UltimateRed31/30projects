# modules and Global variables


def isPalindrome(text: str):
    """returns True if the string is a palindrome"""
    text_nospace = text.replace(" ","",-1)
    l = len(text_nospace) - 1
    half = int(l/2)
    for letter in text_nospace:
        if(l>=half):
            if (letter==text_nospace[l]):
                l=l-1
            else:
                return False
        else:
            return True
    return False



def main():
    text = input("enter your text: ")
    if (isPalindrome(text) == True):
        print("the input text is a Palindrome")
    else:
        print("the input text is not a Palindrome")

if __name__ == "__main__":
    main()