# A function called make_snippet that takes a string as an argument and returns the first five words
# and then a '...' if there are more than that.

def make_snippet(string):
  if len(string.split()) <= 5:
    return string
  return f"{" ".join(string.split()[0: 5])}..."