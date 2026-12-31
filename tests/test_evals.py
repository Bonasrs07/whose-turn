"""The numbers on the page and in the README have to be the ones that are measured."""

import pathlib
import re

from run import SETS, compare, load

ROOT = pathlib.Path(__file__).parent.parent
recorded = load("read_by_model")
scores = [compare(load(name), recorded) for name in SETS]
at_the_end = {way: sum(score[way]["at the end"] for score in scores) for way in scores[0]}


def test_the_page_shows_the_measured_numbers():
    page = (ROOT / "site/public/index.html").read_text()
    shown = {way: int(number) for way, number in re.findall(r'data-way="([^"]+)">(\d+)<', page)}
    assert shown == at_the_end


def test_the_model_reads_better_than_both_simple_ways():
    assert at_the_end["model"] > at_the_end["words"] > at_the_end["whoever did not write last"]


def test_the_demo_shows_what_the_model_read_and_not_the_right_answers():
    from sample import CHATS

    assert all([message["kind"] for message in chat["messages"]] == recorded[chat["id"]] for chat in CHATS)
