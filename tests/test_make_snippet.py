from lib.make_snippet import make_snippet

def test_one_word_input_returns_the_word():
  actual = make_snippet("Word")
  expected = "Word"
  assert actual == expected

  
def test_three_word_input_returns_all_three_words():
  actual = make_snippet("These three words")
  expected = "These three words"
  assert actual == expected

def test_six_word_input_returns_first_five_with_ellipses():
  actual = make_snippet("This is more than five words")
  expected = "This is more than five..."
  assert actual == expected