from note_search.search import search_notes, find_mds

# 搜索文件，忽略非 md 文件
def test_find_markdown_files_ignores_non_markdown(tmp_path):
    notes_dir = tmp_path / "notes"
    notes_dir.mkdir()
    (notes_dir / "python.md").write_text("# Python\n", encoding="utf-8")
    (notes_dir / "draft.txt").write_text("ignore me\n", encoding="utf-8")

    files = find_mds(notes_dir)

    assert files == [notes_dir / "python.md"]


# 搜索文件，忽略大小写
def test_search_file_finds_keyword_case_insensitively(tmp_path):
    notes_dir = tmp_path / "notes"
    notes_dir.mkdir()
    (notes_dir / "python.md").write_text("# Python\n", encoding="utf-8")

    results = search_notes(notes_dir, "python")

    assert len(results) == 1
    assert results[0]["line"] == "# Python"

# 搜索文件，关键词命中，匹配结果包含路径、行号和行内容。
def test_search_notes_finds_keyword(tmp_path):
    notes_dir = tmp_path / "notes"
    notes_dir.mkdir()
    (notes_dir / "python.md").write_text("# Python\n", encoding="utf-8")

    results = search_notes(notes_dir, "Python")

    assert len(results) == 1
    assert results[0]["path"] == str(notes_dir / "python.md")
    assert results[0]["line_number"] == 1
    assert results[0]["line"] == "# Python"

# 搜索文件，关键词未命中返回空列表
def test_search_notes_returns_empty_list_for_missing_keyword(tmp_path):
    notes_dir = tmp_path / "notes"
    notes_dir.mkdir()
    (notes_dir / "python.md").write_text("# Python\n", encoding="utf-8")

    results = search_notes(notes_dir, "java")

    assert results == []