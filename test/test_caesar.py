from src import encrypt, decrypt

def test_caesar_encrypt():
    assert encrypt("abc", 3) == "def"
    assert encrypt("xyz", 2) == "zab"
    assert encrypt("Hello, World!", 5) == "Mjqqt, Btwqi!"
    assert encrypt("Python 3.8", 10) == "Zidryx 3.8"
def test_caesar_decrypt():
    assert decrypt("def", 3) == "abc"
    assert decrypt("zab", 2) == "xyz"
    assert decrypt("Mjqqt, Btwqi!", 5) == "Hello, World!"
    assert decrypt("Zidryx 3.8", 10) == "Python 3.8"
    
