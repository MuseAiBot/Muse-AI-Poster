import poster

def test_platforms():
    assert len(poster.PLATFORMS) == 8
    assert sum(1 for p in poster.PLATFORMS if p['capability'] == 'can_post') == 3

def test_move_to_top():
    q = poster.demo_queue()
    assert poster.move_to_top(q, 2)[0]['id'] == 2
