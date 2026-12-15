def appartient(lst: list, x) -> bool:
    for elt in lst:
        if elt == x:
            return True
    return False


if __name__ == "__main__":
    assert appartient([], 5) is False
    assert appartient([3, 7, 2], 3) is True
    assert appartient([3, 7, 2], 7) is True
    assert appartient([3, 7, 2], 2) is True
    assert appartient([3, 7, 2], 9) is False
    print("recherche.py: ALL ASSERTIONS PASSED")
