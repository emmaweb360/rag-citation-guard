import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import check_citations


def test_check_citations():
    assert check_citations('Fact [1]', {1})['ok']
    assert not check_citations('Fact [9]', {1})['ok']
    assert not check_citations('No citation', {1})['ok']
