
from src.preprocessing.text_cleaner import clean_text


def test_clean_text():

    sample_text = """
    Name: JOHN SMITH

    Email: john@gmail.com

    Skills: PYTHON, C++, C#, Node.js

    Website: https://example.com
    """

    result = clean_text(sample_text)

    print("ORIGINAL TEXT:")
    print(sample_text)

    print("\nCLEANED TEXT:")
    print(result)

    assert "john@gmail.com" not in result
    assert "https://example.com" not in result
    assert "python" in result
    assert "c++" in result
    assert "c#" in result
    assert "node.js" in result

    print("\nAll preprocessing checks passed!")


if __name__ == "__main__":
    test_clean_text()
