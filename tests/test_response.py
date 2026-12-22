import unittest

from backend.response import extract_answer_text


class ExtractAnswerTextTests(unittest.TestCase):
    def test_returns_final_answer_and_ignores_reasoning_metadata(self):
        content = [
            {
                "type": "reasoning",
                "content": [],
                "encrypted_content": "private reasoning payload",
            },
            {
                "type": "text",
                "phase": "final_answer",
                "text": "The relevant answer.",
            },
        ]

        self.assertEqual(extract_answer_text(content), "The relevant answer.")

    def test_preserves_plain_text_content(self):
        self.assertEqual(extract_answer_text("A plain response."), "A plain response.")

    def test_rejects_content_without_answer_text(self):
        with self.assertRaises(ValueError):
            extract_answer_text([{"type": "reasoning", "content": []}])


if __name__ == "__main__":
    unittest.main()
