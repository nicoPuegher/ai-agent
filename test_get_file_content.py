from config import MAX_CHARS
from functions.get_file_content import get_file_content


def test_lorem_truncation():
    text = get_file_content("calculator", "lorem.txt")

    expected_msg = f'[...File "lorem.txt" truncated at {MAX_CHARS} characters]'

    assert text.endswith(expected_msg)
    assert len(text) >= len(expected_msg)


print(get_file_content("calculator", "main.py"))
print(get_file_content("calculator", "pkg/calculator.py"))
print(get_file_content("calculator", "/bin/cat"))
print(get_file_content("calculator", "pkg/does_not_exist.py"))
