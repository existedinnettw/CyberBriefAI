import pytest  # noqa: F401
from pathlib import Path
from pptx import Presentation
from pptx_templater.core import convert


def test_pptx_template():
    template_path = "templates/default_template.pptx"
    output_path = "tests/output/filled_template.pptx"

    title_string = "資安威脅趨勢分析報告"

    context = {
        "slides": [
            {
                "layoutSlideNum": 0,
                "text": {
                    "title": title_string,
                    "content": "This security presentation was generated automatically.",
                    # "date": "2024-06-01",
                },
            },
        ]
    }

    # create output directory and file first
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    convert(template_path, output_path, context)

    # Load the generated presentation to verify content
    prs = Presentation(output_path)

    # ==========================================================

    # Check title slide
    title_slide = prs.slides[0]
    
    # Find the title in any of the shapes
    found_title = False
    for shape in title_slide.shapes:
        if shape.has_text_frame:
            text = shape.text_frame.text  # type: ignore
            print(f"Shape text: {text}")
            if text == title_string:
                found_title = True
                break
    
    assert found_title, f"Expected title '{title_string}' not found in any shape"

    # # Check date placeholder
    # date_shape = title_slide.shapes.placeholders[1]
    # assert date_shape.text == "2024-06-01"
