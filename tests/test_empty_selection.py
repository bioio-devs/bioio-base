from bioio_base.transforms import reduce_to_slice


def test_empty_selection():
    assert reduce_to_slice([]) == []
    assert reduce_to_slice(()) == ()
    assert reduce_to_slice([1, 3, 5]) == slice(1, 6, 2)
