from learner import stars


def test_star_rule():
    assert stars.stars("green", 0.95) == 3
    assert stars.stars("yellow", 0.78) == 2          # yellow near green
    assert stars.stars("yellow", 0.52) == 1          # yellow near red
    assert stars.stars("red", 0.2) == 0
    assert stars.stars(None, None) is None


def test_progress_keeps_the_best(tmp_path, monkeypatch):
    monkeypatch.setattr(stars, "PROFILES_DIR", tmp_path)
    assert stars.record("kid", "see", 1) is True              # first try
    assert stars.record("kid", "see", 0) is False             # worse: nothing changes for the child
    assert stars.record("kid", "see", 3) is True
    assert stars.load("kid")["see"] == {"best": 3, "tries": 3}
    assert stars.total("kid") == 3
    assert stars.status(stars.load("kid"), "see") == "done"
    assert stars.status(stars.load("kid"), "she") == "not started"
    stars.record("kid", "she", 2)
    assert stars.status(stars.load("kid"), "she") == "in progress"
    stars.forget("kid")
    assert stars.load("kid") == {}
    assert stars.record(None, "see", 3) is False


def test_sounds_open_one_after_the_other():
    from learner.lessons import ORDER
    assert ORDER[:2] == ["she", "see"]
    none = {}
    assert stars.unlocked(none, ORDER[0]) and not any(stars.unlocked(none, w) for w in ORDER[1:])
    assert stars.frontier(none) == ORDER[0]
    one = {ORDER[0]: {"best": 1, "tries": 1}}                     # one star is not enough: the pass line is PASS_STARS (2)
    assert not stars.unlocked(one, ORDER[1]) and stars.frontier(one) == ORDER[0]
    two = {ORDER[0]: {"best": 2, "tries": 1}}                     # two stars open the next sound, even if it is not 3
    assert stars.unlocked(two, ORDER[1]) and not stars.unlocked(two, ORDER[2])
    assert stars.frontier(two) == ORDER[1]
    red = {ORDER[0]: {"best": 0, "tries": 4}}                     # tried, no star yet: still closed
    assert not stars.unlocked(red, ORDER[1]) and stars.frontier(red) == ORDER[0]
    every = {w: {"best": 2, "tries": 1} for w in ORDER}
    assert all(stars.unlocked(every, w) for w in ORDER) and stars.frontier(every) is None


def test_the_pass_line_is_crossed_once():
    assert stars.passed_now(0, 2) and stars.passed_now(1, 3) and stars.passed_now(1, 2)
    assert not stars.passed_now(2, 3) and not stars.passed_now(0, 1) and not stars.passed_now(3, 3)


def test_starting_over_clears_only_the_stars(tmp_path, monkeypatch):
    from learner import children
    monkeypatch.setattr(stars, "PROFILES_DIR", tmp_path)
    monkeypatch.setattr(children, "_FILE", tmp_path / "_children.json")
    children.set_gender("kid", "girl")
    for w in ("she", "see"):
        stars.record("kid", w, 3)
    assert stars.total("kid") == 6 and stars.unlocked(stars.load("kid"), "fee")
    stars.forget("kid")                                           # what the "play again from the start" button does to the progress
    assert stars.total("kid") == 0 and stars.frontier(stars.load("kid")) == "she"
    assert not stars.unlocked(stars.load("kid"), "see")           # the sounds are closed again
    assert children.gender("kid") == "girl"                       # boy or girl is not touched


def test_boy_or_girl_is_kept(tmp_path, monkeypatch):
    from learner import children
    monkeypatch.setattr(children, "_FILE", tmp_path / "_children.json")
    assert children.gender("Mia") is None
    children.set_gender("Mia", "girl")
    children.set_gender("Mia", "dragon")                          # not a choice: ignored
    assert children.gender("Mia") == "girl"
    children.forget("Mia")
    assert children.gender("Mia") is None


def test_app_files_are_not_listed_as_children(tmp_path, monkeypatch):
    from fricative import calibrated
    monkeypatch.setattr(calibrated, "PROFILES_DIR", tmp_path)
    (tmp_path / "_children.json").write_text("{}", encoding="utf-8")          # boy/girl and the admin mark (learner/children.py), not a child
    calibrated.create_profile("Mia")
    assert calibrated.list_profiles() == ["Mia"]
    assert calibrated.create_profile("_children") == "children"               # a new name cannot start with "_" (those are the app's own files)


def test_admin_profile_is_marked_by_hand(tmp_path, monkeypatch):
    from learner import children
    monkeypatch.setattr(children, "_FILE", tmp_path / "_children.json")
    (tmp_path / "_children.json").write_text('{"admin KT": {"gender": "boy", "admin": true}, "Mia": {"gender": "girl"}}', encoding="utf-8")
    assert children.is_admin("admin KT") and not children.is_admin("Mia") and not children.is_admin(None)
    children.set_gender("admin KT", "girl")                       # changing boy/girl keeps the admin mark
    assert children.is_admin("admin KT")
