from pathlib import Path
import zipfile
import xml.etree.ElementTree as ET

POLICY_FILE = Path(__file__).parent / "Leave_Policy_v1.0_Draft.docx"

def load_policy():
    with zipfile.ZipFile(POLICY_FILE) as doc:
        xml_content = doc.read("word/document.xml")

    root = ET.fromstring(xml_content)

    namespace = {
        "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
    }

    paragraphs = []

    for paragraph in root.findall(".//w:p", namespace):
        text = "".join(
            node.text or ""
            for node in paragraph.findall(".//w:t", namespace)
        )

        if text.strip():
            paragraphs.append(text)

    return "\n".join(paragraphs)


if __name__ == "__main__":
    policy = load_policy()
    print(policy)
    print("\nHR Policy loaded successfully")