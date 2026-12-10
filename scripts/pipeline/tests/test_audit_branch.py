"""ENG-S5: the text-from-source check catches invented text and tolerates OCR furniture."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from audit_branch import bronze_text, match_share, shingles, words  # noqa: E402

OCR = ("Commentary .—The first purport of the Vedas, the \nacquisition of knowledge of the Brahman by renuncia¬ \n"
       "tion of all desires has been explained 14 ISAVASYA UPANISHAD. in the first mantra Isavasyam, etc. <x")


def test_copied_text_scores_high_despite_hyphens_and_running_head():
    rec = "The first purport of the Vedas, the acquisition of knowledge of the Brahman by renunciation of all desires has been explained"
    assert match_share(rec, shingles(words(OCR))) > 0.85


def test_invented_paraphrase_scores_low():
    rec = "Shankara teaches that renouncing desire leads to the knowledge of Brahman, which is the first aim of scripture."
    assert match_share(rec, shingles(words(OCR))) < 0.5


def test_stray_angle_bracket_in_ocr_text_is_kept(tmp_path):
    f = tmp_path / "x_djvu.txt"
    f.write_text("a < b and later c > d and text", encoding="utf8")
    assert "later" in bronze_text(f)


def test_short_record_checked_as_word_sequence():
    raw = words("24. Ignorance is its cause. And more text follows here.")
    assert match_share("Ignorance is its cause.", shingles(raw), raw_joined=" " + " ".join(raw) + " ") == 1.0
