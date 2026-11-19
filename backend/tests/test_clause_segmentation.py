from app.services.clause_segmentation import segment_clauses


def test_segments_english_sentences():
    text = (
        "Payment is due within thirty days. "
        "The agreement renews automatically each year. "
        "Either party may cancel with written notice."
    )

    clauses = segment_clauses(text)

    assert len(clauses) == 3
    assert [clause.clause_id for clause in clauses] == [
        "CL-001",
        "CL-002",
        "CL-003",
    ]
    assert clauses[0].text == "Payment is due within thirty days."
    assert clauses[2].order == 2


def test_segments_arabic_punctuation():
    text = (
        "يلتزم المستخدم بالدفع خلال ثلاثين يومًا. "
        "يتجدد العقد تلقائيًا كل سنة؛ "
        "يمكن الإلغاء بإشعار خطي؟"
    )

    clauses = segment_clauses(text)

    assert len(clauses) == 3
    assert clauses[1].text == "يتجدد العقد تلقائيًا كل سنة؛"


def test_segments_numbered_clauses():
    text = (
        "Agreement Terms\n"
        "1. Payment is due within thirty days.\n"
        "2. Either party may cancel with written notice."
    )

    clauses = segment_clauses(text)

    assert len(clauses) == 3
    assert clauses[0].text == "Agreement Terms"
    assert clauses[1].text.startswith("1. Payment")
    assert clauses[2].text.startswith("2. Either party")


def test_character_positions_match_source_text():
    text = "  Payment is required.   Cancellation requires notice.  "

    clauses = segment_clauses(text)

    for clause in clauses:
        assert text[clause.start_character:clause.end_character] == clause.text


def test_empty_text_returns_no_clauses():
    assert segment_clauses("   \n\n   ") == []