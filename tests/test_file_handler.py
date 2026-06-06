"""Tests for file_handler module."""

import pytest

from src.file_handler import (
    append_text,
    copy_file,
    file_exists,
    get_extension,
    get_file_size,
    list_files,
    read_csv_as_dicts,
    read_json,
    read_lines,
    read_text,
    safe_delete,
    write_csv_from_dicts,
    write_json,
    write_text,
)


@pytest.fixture
def tmp_dir(tmp_path):
    return tmp_path


class TestReadWriteText:
    def test_write_and_read(self, tmp_dir):
        path = tmp_dir / "test.txt"
        write_text(path, "hello world")
        assert read_text(path) == "hello world"

    def test_write_creates_parent_dirs(self, tmp_dir):
        path = tmp_dir / "sub" / "dir" / "test.txt"
        write_text(path, "nested")
        assert read_text(path) == "nested"

    def test_overwrite(self, tmp_dir):
        path = tmp_dir / "test.txt"
        write_text(path, "first")
        write_text(path, "second")
        assert read_text(path) == "second"


class TestReadWriteJson:
    def test_write_and_read(self, tmp_dir):
        path = tmp_dir / "test.json"
        data = {"key": "value", "number": 42}
        write_json(path, data)
        assert read_json(path) == data

    def test_custom_indent(self, tmp_dir):
        path = tmp_dir / "test.json"
        write_json(path, {"a": 1}, indent=4)
        content = read_text(path)
        assert '    "a"' in content

    def test_nested_data(self, tmp_dir):
        path = tmp_dir / "test.json"
        data = {"nested": {"key": [1, 2, 3]}}
        write_json(path, data)
        assert read_json(path) == data


class TestReadLines:
    def test_basic(self, tmp_dir):
        path = tmp_dir / "lines.txt"
        write_text(path, "line1\nline2\nline3")
        assert read_lines(path) == ["line1", "line2", "line3"]

    def test_empty_file(self, tmp_dir):
        path = tmp_dir / "empty.txt"
        write_text(path, "")
        assert read_lines(path) == []


class TestAppendText:
    def test_append(self, tmp_dir):
        path = tmp_dir / "test.txt"
        write_text(path, "hello")
        append_text(path, " world")
        assert read_text(path) == "hello world"

    def test_append_creates_file(self, tmp_dir):
        path = tmp_dir / "new.txt"
        append_text(path, "first")
        assert read_text(path) == "first"


class TestFileExists:
    def test_exists(self, tmp_dir):
        path = tmp_dir / "test.txt"
        write_text(path, "x")
        assert file_exists(path) is True

    def test_not_exists(self, tmp_dir):
        assert file_exists(tmp_dir / "nope.txt") is False

    def test_directory_is_not_file(self, tmp_dir):
        assert file_exists(tmp_dir) is False


class TestGetFileSize:
    def test_basic(self, tmp_dir):
        path = tmp_dir / "test.txt"
        write_text(path, "hello")
        assert get_file_size(path) == 5


class TestListFiles:
    def test_basic(self, tmp_dir):
        write_text(tmp_dir / "a.txt", "a")
        write_text(tmp_dir / "b.py", "b")
        files = list_files(tmp_dir)
        assert len(files) == 2

    def test_with_pattern(self, tmp_dir):
        write_text(tmp_dir / "a.txt", "a")
        write_text(tmp_dir / "b.py", "b")
        txt_files = list_files(tmp_dir, pattern="*.txt")
        assert len(txt_files) == 1
        assert txt_files[0].endswith("a.txt")

    def test_recursive(self, tmp_dir):
        (tmp_dir / "sub").mkdir()
        write_text(tmp_dir / "a.txt", "a")
        write_text(tmp_dir / "sub" / "b.txt", "b")
        files = list_files(tmp_dir, pattern="*.txt", recursive=True)
        assert len(files) == 2


class TestGetExtension:
    def test_basic(self):
        assert get_extension("file.txt") == ".txt"

    def test_no_extension(self):
        assert get_extension("file") == ""

    def test_multiple_dots(self):
        assert get_extension("archive.tar.gz") == ".gz"


class TestCsvOperations:
    def test_write_and_read(self, tmp_dir):
        path = tmp_dir / "data.csv"
        data = [{"name": "Alice", "age": "30"}, {"name": "Bob", "age": "25"}]
        write_csv_from_dicts(path, data)
        result = read_csv_as_dicts(path)
        assert result == data

    def test_custom_fieldnames(self, tmp_dir):
        path = tmp_dir / "data.csv"
        data = [{"name": "Alice", "age": "30"}]
        write_csv_from_dicts(path, data, fieldnames=["age", "name"])
        content = read_text(path)
        assert content.startswith("age,name")

    def test_write_empty_data(self, tmp_dir):
        path = tmp_dir / "empty.csv"
        write_csv_from_dicts(path, [])
        assert not file_exists(path)


class TestSafeDelete:
    def test_delete_existing(self, tmp_dir):
        path = tmp_dir / "test.txt"
        write_text(path, "x")
        assert safe_delete(path) is True
        assert not file_exists(path)

    def test_delete_nonexistent(self, tmp_dir):
        assert safe_delete(tmp_dir / "nope.txt") is False


class TestCopyFile:
    def test_basic_copy(self, tmp_dir):
        src = tmp_dir / "src.txt"
        dst = tmp_dir / "dst.txt"
        write_text(src, "content")
        copy_file(src, dst)
        assert read_text(dst) == "content"

    def test_copy_creates_parent_dirs(self, tmp_dir):
        src = tmp_dir / "src.txt"
        dst = tmp_dir / "sub" / "dir" / "dst.txt"
        write_text(src, "nested copy")
        copy_file(src, dst)
        assert read_text(dst) == "nested copy"
