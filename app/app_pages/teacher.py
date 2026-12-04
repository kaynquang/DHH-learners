"""Teacher view: the recording as a readable spectrogram, for every sound, with what the scoring did with it, so a teacher or a researcher
can follow a child alongside the learner app (record here, upload a file, or open the child's latest try in a lesson when saving is on:
learner/kept_audio.py).

The picture is the whole recording (time in seconds, frequency in Hz, dB scale) with the stretch the scoring measured shaded, and for
/s/, /ʃ/ and /f/ the /s/-/ʃ/ boundary of the child's voice size. Next to it: what the child was shown (label, stars), the recording quality,
the voice size, and the numbers behind the verdict. Nothing is stored.
"""
import pandas as pd
import streamlit as st

from fricative import gop, phoneme_check, vtl
from fricative.audio import limit_duration, load
from fricative.calibrated import load_voice, voice_scale
from fricative.noise import recording_quality
from fricative.pipeline import score_fricative
from fricative.plots import gop_figure, teacher_spectrogram
from learner import kept_audio, result, stars
from learner.lessons import LESSONS, ORDER
from views.autorecord import auto_record, playback

st.title("Teacher view")
st.caption("See the sound the child just made, for every sound, with the numbers behind the score.")

keep = st.toggle("Save the learner app's recordings (only when the parents have agreed)", value=kept_audio.enabled(), key="tv_keep",
                 help="Off: the learner app keeps no audio. On: it keeps the latest try of each word for each child (a new try replaces the old one), "
                      "so that it can be opened here with “Learner app”. Nothing is kept without a child chosen. Switching off keeps what is there; "
                      "delete a try with its button below.")
if keep != kept_audio.enabled():
    kept_audio.set_enabled(keep)

profile = st.session_state.get("profile_select")
child = None if profile in (None, "No profile") else profile

c1, c2, c3 = st.columns([3, 2, 2])
word = c1.segmented_control("Target sound", ORDER, default="see", required=True, key="tv_word", format_func=lambda w: LESSONS[w].label)
phone = LESSONS[word].phone
source = c3.segmented_control("Input", ["Record", "Upload", "Learner app"], default="Record", required=True, key="tv_source",
                              help="Learner app: the latest try a child made in the lesson (only kept while saving is on).")
kept = None                                 # what was kept about a learner-app try: what the child was shown, the live guide's numbers
if source == "Learner app":
    names = kept_audio.children()
    if not names:
        st.info("No learner-app recording is kept. Switch saving on above (with the parents' agreement); the next tries in the lessons are then kept.",
                icon=":material/folder_off:")
        st.stop()
    child = st.selectbox("Child", names, index=names.index(child) if child in names else 0, key="tv_kept_child")
    tries = kept_audio.latest(child)
    if word not in tries:
        have = ", ".join(LESSONS[w].label + " " + w for w in ORDER if w in tries) or "none"
        st.info(f"No kept try of “{word}” for {child}. Kept words: {have}.", icon=":material/mic_off:")
        st.stop()
    kept = tries[word]
voice = load_voice(child)
scale = c2.number_input("Voice size ×", 0.5, 2.0, value=float(kept["voice_scale"]) if kept and kept.get("voice_scale") else float(voice_scale(child)),
                        step=0.01, key=f"tv_scale_{child}_{kept['time'] if kept else ''}",
                        help="Moves the /s/-/ʃ/ boundary for this child (1.00 = the adult thresholds). From the child's Sound Check in the learner app "
                             "(for a learner-app try: the value used then); change it to see what a different value would do.")
if voice:
    st.caption(f"Child “{child}”: F3 of “aaa” {voice['f3_hz']:.0f} Hz, voice size ×{voice['scale']:.2f}.")
else:
    st.caption("No Sound Check for the chosen profile: voice size ×1.00 (pick a profile in the sidebar, or type a value).")

data, name = None, None
if source == "Record":
    st.caption(f"Say “{word}”. It stops by itself after 3 seconds.")
    rec = auto_record("tv_rec")
    if rec is not None:
        data, name = rec, "recording.wav"
elif source == "Upload":
    up = st.file_uploader("Upload a wav or mp3 file (for example a recording from the Log page)", type=["wav", "mp3"], key="tv_upload")
    if up is not None:
        data, name = up.getvalue(), up.name
else:
    data, name = kept_audio.audio(child, word), f"{word}.wav"
    k1, k2 = st.columns([4, 1])
    k1.caption(f"{child}'s latest try of “{word}” in the lesson, {kept['time'].replace('T', ' ')}.")
    if k2.button("Delete this recording", key="tv_kept_delete", icon=":material/delete:"):
        kept_audio.delete(child, word)
        st.rerun()
if data is None:
    st.info("Record or upload a word to begin.", icon=":material/mic:")
    st.stop()

playback(data, "tv_play", name)
try:
    sound, _ = limit_duration(load(data, name))
except ValueError as exc:
    st.error(str(exc))
    st.stop()

th = vtl.thresholds(scale)
windows: list[tuple[float, float, str]] = []
lines: list[tuple[float, str]] = []
numbers: list[tuple[str, str]] = []
tracks_fig = None

if phone in ("s", "sh", "f"):
    s = score_fricative(sound, phone, None, th)
    lines.append((th.cog_s_sh_hz, f"/s/–/ʃ/ boundary {th.cog_s_sh_hz:.0f} Hz"))
    if s.boundaries:
        windows.append((s.boundaries.onset_s, s.boundaries.offset_s, "hiss measured"))
    if s.measures:
        m = s.measures
        numbers += [("Hiss", f"{m.onset_s:.3f} to {m.offset_s:.3f} s ({m.duration_ms:.0f} ms)"), ("CoG of the hiss", f"{m.cog_hz:.0f} Hz"),
                    ("Relative amplitude (hiss vs vowel)", "–" if m.relamp_db is None else f"{m.relamp_db:.1f} dB"),
                    ("Thresholds used", f"CoG {th.cog_s_sh_hz:.0f} ± {th.cog_margin_hz:.0f} Hz, relamp {th.relamp_f_db:.0f} ± {th.relamp_margin_db:.0f} dB")]
    if s.rule_verdict:
        numbers.append(("Rule (numbers only)", f"{s.rule_verdict.color}: {s.rule_verdict.message}"))
    if s.verdict:
        numbers.append(("After the recogniser", f"{s.verdict.color}: {s.verdict.message}"))
    if s.notice:
        numbers.append(("Not scored because", s.notice))
elif phone in gop.SUPPORTED and phoneme_check.available():
    g = gop.score(sound, phone)
    if g is None:
        numbers.append(("Not scored because", "No speech was heard."))
    else:
        windows.append((g.start_s, g.end_s, "GOP window"))
        numbers += [("Window analysed", f"{g.start_s:.3f} to {g.end_s:.3f} s"), ("Decoded", " ".join(g.phones) or "–"),
                    ("Probabilities", ", ".join(f"/{n}/ {p:.2f}" for n, p in sorted(g.probs.items(), key=lambda kv: -kv[1])))]
        tracks_fig = gop_figure(g.tracks, phone, g.start_s, g.end_s)
        v = gop.verdict(g, phone)
        numbers.append(("Verdict", "not sure which sound" if v is None else f"{v.color}: {v.message}"))
else:
    numbers.append(("Not scored", "No scoring is available for this sound on this machine."))

st.plotly_chart(teacher_spectrogram(sound, windows, lines), width="stretch",
                alt="Spectrogram of the whole recording, with the part the scoring measured shaded")

left, right = st.columns(2)
with left:
    st.subheader("What the child saw")
    if kept is not None:                                        # a learner-app try: what was shown then, not a new scoring of the file
        live = kept.get("live") or {}
        if kept.get("problem"):
            st.warning(f"Not scored: the recording was {kept['problem']} (the child was asked to record again).")
        elif kept.get("color") is None:
            st.warning(kept.get("notice") or "Nothing could be scored.")
        else:
            earned = kept.get("stars") or 0
            st.markdown(f"**{kept.get('label', '')}** · {kept.get('message', '')}  \n{'★' * earned}{'☆' * (stars.MAX_STARS - earned)}  ({earned} of {stars.MAX_STARS} stars)")
            if kept.get("tip"):
                st.caption(kept["tip"])
            if kept.get("closeness") is not None:
                st.caption(f"Closeness to the target: {kept['closeness']:.2f} (green from 0.80, yellow 0.50 to 0.80, red below)")
        if live:
            st.subheader("Live guide (the lesson's result comes from these)")
            la, lb, lc = st.columns(3)
            la.metric("Hiss", f"{int(live.get('hiss') or 0)} ms")
            lb.metric("In the green zone", f"{int(live.get('inZone') or 0)} ms")
            lc.metric("Then the smile", "yes" if live.get("win") else "no")
            st.caption(f"Held practice of {LESSONS[word].label}: green from {result.HELD_GREEN_MS} ms in the zone, yellow from {result.HELD_YELLOW_MS} ms, "
                       f"no score under {result.HELD_MIN_MS} ms of hiss. The numbers on the right are the word rules run on the same recording, "
                       "so they can differ from the lesson's result.")
    res = result.score(data, phone, scale) if kept is None else None
    if res is None:
        pass
    elif res.color is None:
        st.warning(res.notice or "Nothing could be scored.")
    else:
        earned = stars.stars(res.color, res.closeness)
        st.markdown(f"**{res.label}** · {res.message}  \n{'★' * earned}{'☆' * (stars.MAX_STARS - earned)}  ({earned} of {stars.MAX_STARS} stars)")
        if res.tip:
            st.caption(res.tip)
        if res.closeness is not None:
            st.caption(f"Closeness to the target: {res.closeness:.2f} (green from 0.80, yellow 0.50 to 0.80, red below)")
    q = recording_quality(sound)
    st.subheader("Recording quality")
    qa, qb, qc = st.columns(3)
    qa.metric("Louder than the room by", f"{q.snr_db:.0f} dB")
    qb.metric("Level", f"{q.level_db:.0f} dBFS")
    qc.metric("Verdict", {None: "fine", "noisy": "too noisy", "quiet": "too quiet", "loud": "too loud"}[q.problem])
with right:
    st.subheader("Numbers behind the verdict")
    st.dataframe(pd.DataFrame(numbers, columns=["Measure", "Value"]), hide_index=True, width="stretch")
if tracks_fig is not None:
    st.subheader("How likely each sound is, over time")
    st.plotly_chart(tracks_fig, width="stretch", alt="Probability of each candidate sound over time")
