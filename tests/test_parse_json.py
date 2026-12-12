import json

from article_writer.models.llm_client import _parse_json


def test_a_fenced_reply_is_unwrapped():
    assert _parse_json('```json\n{"a": 1}\n```') == {"a": 1}


def test_code_fences_inside_string_values_are_left_alone():
    raw = json.dumps({"paragraphs": [{"text": "示例代码：```python\nprint(1)\n``` 结束"}]}, ensure_ascii=False)
    assert _parse_json(raw)["paragraphs"][0]["text"].startswith("示例代码：```python")
