from database.db import get_connection


def save_course_info(course_info):

    conn = get_connection()

    cursor = conn.cursor()

    query = """
    INSERT INTO curriculum
    (
        course_code,
        course_title,
        prerequisite,
        ltpslc,
        theory_hours,
        lab_hours,
        contact_hours,
        self_learning,
        total_hours
    )

    VALUES
    (%s,%s,%s,%s,%s,%s,%s,%s,%s)

    RETURNING id;
    """

    cursor.execute(

        query,

        (

            course_info["course_code"],
            course_info["course_title"],
            course_info["prerequisite"],
            course_info["ltpslc"],
            course_info["theory_hours"],
            course_info["lab_hours"],
            course_info["contact_hours"],
            course_info["self_learning"],
            course_info["total_hours"]

        )

    )

    curriculum_id = cursor.fetchone()[0]

    conn.commit()

    cursor.close()

    conn.close()

    return curriculum_id