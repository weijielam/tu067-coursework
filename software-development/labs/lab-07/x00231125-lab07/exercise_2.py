"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 6
- Exercise: 2

Program Description: 
Create a program that helps prepare a sentence for a web URL.  
In a http URL, a URL string cannot contain a space, so URL encoding is used. Ask 
the user to enter a sentence and replace any spaces with “%20”, you must use 
a for loop. 
For example: 
Keith Nolan => Keith%20Nolan

"""
UNENCODED_SPACE = " "
ENCODED_SPACE = "%20"

def encode_url(url, search, replace):
    encoded_url = ""
    for char in url:
        if (char == search):
            encoded_url += replace
        else:
            encoded_url += char
    return encoded_url

if __name__ == "__main__":
    url = str(input("Enter URL: "))
    fixed_url = encode_url(url, UNENCODED_SPACE, ENCODED_SPACE)
    print(fixed_url)
