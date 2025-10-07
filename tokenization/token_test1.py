import tiktoken                 


encoding=tiktoken.encoding_for_model("gpt-4o")

text="hello how are you!"
tokens=encoding.encode(text)


#encoding the values
print("Tokens ->",tokens) #gpt-4o  Tokens -> [24912, 1495, 553, 481, 0]


#lets decode this again to what we got Tokens -> [24912, 1495, 553, 481, 0]
decoded=encoding.decode([24912, 1495, 553, 481, 0])
print("Decoded value ->",decoded)   