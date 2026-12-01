import unittest
from lms import assignment_status, demo_database, publish_assignment, submit_assignment


class LearningWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.db = demo_database()
        self.addCleanup(self.db.close)
        self.assignment = publish_assignment(self.db, 1, 10, "Test assignment")

    def test_submission_updates_without_duplicate(self):
        submit_assignment(self.db, 2, self.assignment, "first")
        submit_assignment(self.db, 2, self.assignment, "revision")
        self.assertEqual(self.db.execute("SELECT answer FROM submissions").fetchall(),
                         [("revision",)])
        self.assertEqual([row["submitted"] for row in assignment_status(
            self.db, 1, self.assignment)], [True, False])

    def test_teacher_cannot_publish_to_another_class(self):
        with self.assertRaises(PermissionError):
            publish_assignment(self.db, 4, 10, "Unauthorised")

    def test_student_cannot_submit_to_another_class(self):
        with self.assertRaises(PermissionError):
            submit_assignment(self.db, 5, self.assignment, "Unauthorised")

    def test_teacher_cannot_read_another_class_report(self):
        with self.assertRaises(PermissionError):
            assignment_status(self.db, 4, self.assignment)
