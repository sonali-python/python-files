text = "I love automation testing"
rev_text= reversed(text)
print(rev_text)
words = text.split()

print("Word count:", len(words))
print (words)
rev_word = " ".join(words[::-1])
print ("Reverse of text is :",rev_word)

n= "hello"
m= "".join(reversed(n))
print (m)