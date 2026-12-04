from learner import kept_audio


def _use(tmp_path, monkeypatch):
    monkeypatch.setattr(kept_audio, "DIR", tmp_path / "learner_audio")


def test_nothing_is_kept_while_saving_is_off(tmp_path, monkeypatch):
    _use(tmp_path, monkeypatch)
    assert kept_audio.enabled() is False                                 # off until someone switches it on
    assert kept_audio.save("Mia", "she", b"RIFF....", {"color": "green"}) is False
    assert kept_audio.children() == [] and not (tmp_path / "learner_audio" / "Mia").exists()


def test_only_the_latest_try_of_each_word_is_kept(tmp_path, monkeypatch):
    _use(tmp_path, monkeypatch)
    kept_audio.set_enabled(True)
    assert kept_audio.save("admin KT", "she", b"first", {"color": "red"})
    assert kept_audio.save("admin KT", "she", b"second", {"color": "green", "live": {"hiss": 1200, "inZone": 900}})
    kept_audio.save("admin KT", "fee", b"third", {"color": "yellow"})
    assert kept_audio.children() == ["admin KT"]
    tries = kept_audio.latest("admin KT")
    assert set(tries) == {"she", "fee"}
    assert kept_audio.audio("admin KT", "she") == b"second"                    # the newer try replaced the older one
    assert tries["she"]["color"] == "green" and tries["she"]["live"]["inZone"] == 900 and tries["she"]["time"]


def test_a_try_is_deleted_by_hand_and_a_guest_is_never_kept(tmp_path, monkeypatch):
    _use(tmp_path, monkeypatch)
    kept_audio.set_enabled(True)
    assert kept_audio.save(None, "she", b"x", {}) is False                     # no child chosen: nothing to keep it under
    kept_audio.save("Mia", "she", b"x", {})
    kept_audio.delete("Mia", "she")
    assert kept_audio.audio("Mia", "she") is None and kept_audio.children() == []
    kept_audio.set_enabled(False)                                              # switching off keeps what is there (deleting is by hand)
    assert kept_audio.enabled() is False


def test_odd_names_stay_inside_the_folder(tmp_path, monkeypatch):
    _use(tmp_path, monkeypatch)
    kept_audio.set_enabled(True)
    kept_audio.save("../evil", "she", b"x", {})
    assert not (tmp_path / "evil").exists()
    assert kept_audio.children() == ["../evil"] and kept_audio.audio("../evil", "she") == b"x"
