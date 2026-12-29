
from src.skills.skill_extractor import extract_skills


def test_skill_extraction():

    resume_text = """
    Technical Skills:

    Python, Java, C++, SQL, Machine Learning,
    Deep Learning, TensorFlow, Pandas, NumPy,
    HTML, CSS, JavaScript, Git, Power BI.

    """

    result = extract_skills(resume_text)

    print("\nEXTRACTED TECHNICAL SKILLS:")
    print("---------------------------")

    for skill in result:
        print(skill)

    assert "Python" in result
    assert "C++" in result
    assert "Machine Learning" in result
    assert "TensorFlow" in result
    assert "Power BI" in result

    assert len(result) == len(set(result))

    print(f"\nTotal skills detected: {len(result)}")
    print("\nAll skill extraction checks passed!")


if __name__ == "__main__":
    test_skill_extraction()
