from extractor.entity_extractor import extract_course_info
from extractor.objective_extractor import extract_course_objectives
from extractor.unit_extractor import extract_units
from extractor.outcome_extractor import extract_course_outcomes
from extractor.textbook_extractor import extract_textbooks
from extractor.reference_book_extractor import extract_reference_books
from extractor.web_url_extractor import extract_web_urls
from extractor.experiment_extractor import extract_experiments


def build_curriculum_json(text):
    """
    Build a complete curriculum JSON object.
    """

    curriculum = {
        "course_info": extract_course_info(text),
        "course_objectives": extract_course_objectives(text),
        "units": extract_units(text),
        "course_outcomes": extract_course_outcomes(text),
        "textbooks": extract_textbooks(text),
        "reference_books": extract_reference_books(text),
        "web_urls": extract_web_urls(text),
        "experiments": extract_experiments(text)
    }

    return curriculum