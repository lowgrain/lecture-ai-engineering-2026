"""ツールのテスト（LLMもAPIキーも使わない）。"""

import json

from app import tools


def test_glossary_ids_are_unique_and_related_links_exist():
    terms = tools.load_glossary()
    ids = [t["id"] for t in terms]
    assert len(ids) == len(set(ids))
    for t in terms:
        for r in t["related"]:
            assert r in ids, f"{t['id']} の related に存在しない id: {r}"


def test_search_finds_term_by_name_and_alias():
    for query in ["LoRA", "lora", "Low-Rank Adaptation"]:
        hits = json.loads(tools.search_glossary(query))
        assert hits[0]["term"] == "LoRA", query


def test_search_finds_course_specific_term():
    hits = json.loads(tools.search_glossary("lecNN-start"))
    assert hits[0]["term"] == "lecNN-start タグ"


def test_search_limits_number_of_results():
    hits = json.loads(tools.search_glossary("エージェント"))
    assert 1 <= len(hits) <= tools.MAX_RESULTS


def test_search_reports_not_found():
    assert "見つかりませんでした" in tools.search_glossary("存在しない用語xyz")


def test_lecture_summary():
    assert "エージェント" in tools.get_lecture_summary(3)
    assert "まだありません" in tools.get_lecture_summary(99)


def test_default_question_of_lecture1_is_answerable_from_glossary():
    """第1回の既定の質問（app.ask）は、第3回のエージェントが用語集で正しく答えられること。"""
    from app.ask import DEFAULT_QUESTION

    assert "3レベル" in DEFAULT_QUESTION
    hits = json.loads(tools.search_glossary("3レベル"))
    assert hits[0]["term"] == "宿題の3レベル"


def test_make_quiz():
    """指定した講義回の用語から確認問題が作られること。"""
    result = json.loads(tools.make_quiz(2))
    entries = [entry for entry in tools.load_glossary() if entry["lecture"] == 2]

    assert any(
        result["question"] == f"「{entry['term']}」の意味は？"
        and result["answer"] == entry["definition"]
        for entry in entries
    )


def test_make_quiz_reports_invalid_lecture():
    """範囲外の講義回を指定すると、指定可能な回が案内されること。"""
    result = tools.make_quiz(99)
    available = sorted({entry["lecture"] for entry in tools.load_glossary()})
    available_text = "、".join(f"第{n}回" for n in available)

    assert "第99回の用語が見つかりませんでした。" in result
    assert f"指定可能な講義回は{available_text}です。" in result
    assert "この中から講義回を指定してください。" in result
