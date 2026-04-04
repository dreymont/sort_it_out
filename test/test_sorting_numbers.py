from src.main import Rack
def test_empty_rack():
    rack = Rack()

    assert rack.balls == []

def test_one_ball():
    rack = Rack()
    rack.add(3)

    assert rack.balls == [3]

def test_two_balls():
    rack = Rack()
    rack.add(20)
    rack.add(10)

    assert rack.balls == [10, 20]

def test_five_balls():
    rack = Rack()
    rack.add(7)
    rack.add(5)
    rack.add(55)
    rack.add(30)
    rack.add(45)

    assert rack.balls ==[5, 7, 30, 45, 55]

def test_edge_cases():
    rack = Rack()
    rack.add(7)
    rack.add(59)
    rack.add(55)
    rack.add(0)
    rack.add(45)

    assert rack.balls == [0, 7, 45, 55, 59]