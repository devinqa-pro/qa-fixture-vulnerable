import unittest

from redaction import public_record


class RedactionTests(unittest.TestCase):
    def test_unknown_fields_are_dropped(self):
        self.assertEqual(
            {"event": "check-in"},
            public_record({"event": "check-in", "private_note": "synthetic"}),
        )
