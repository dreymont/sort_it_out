from src.main import CharSorter

def test_no_letters():
    sort = CharSorter()

    assert sort.letters== ''

def test_one_letter():
    sort = CharSorter()
    sort.add("c")

    assert sort.letters== 'c'



def test_five_letters():
    sort = CharSorter()
    sort.add("c")
    sort.add("a")

    assert sort.letters == 'ac'

def test_two_letters():
    sort = CharSorter()
    sort.add("c")
    sort.add("a")
    sort.add("d")
    sort.add("a")
    sort.add("g")

    assert sort.letters== 'aacdg'

def test_add_text():
    sort = CharSorter()
    sort.add_text("Cab")
    assert sort.letters == 'abc'

def test_add_sentence():
    sort = CharSorter()
    sort.add_text("Cab is red")
    assert sort.letters == 'abcdeirs'

def test_kata_example():
    sort = CharSorter()
    sort.add_text("When not studying nuclear physics, Bambi likes to play beach volleyball.")
    assert sort.letters == 'aaaaabbbbcccdeeeeeghhhiiiiklllllllmnnnnooopprsssstttuuvwyyyy'