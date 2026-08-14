from database.db import get_connection


def save_objectives(curriculum_id, objectives):

    conn = get_connection()

    cursor = conn.cursor()

    query = """
        INSERT INTO course_objectives
        (
            curriculum_id,
            objective
        )

        VALUES
        (%s, %s)
    """

    for obj in objectives:

        cursor.execute(
            query,
            (
                curriculum_id,
                obj
            )
        )

    conn.commit()

    cursor.close()

    conn.close()