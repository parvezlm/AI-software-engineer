import tiktoken

# Note: cl100k_base is a particular tokenizer, not the tokenizer used by every model.
encoding = tiktoken.get_encoding("cl100k_base")
text = "Angular is an amazing frontend framework!"
tokens = encoding.encode(text)

print("Token IDs:", tokens)
print("Token count:", len(tokens))
print("Decoded text:", encoding.decode(tokens))
