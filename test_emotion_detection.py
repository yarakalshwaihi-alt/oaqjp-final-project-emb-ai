"""Verify dominant emotions against the Watson service."""
import unittest
from EmotionDetection import emotion_detector


class EmotionDetectionTests(unittest.TestCase):
    """Exercise the detector with one example per emotion."""

    def test_dominant_emotions(self):
        """Check five representative inputs."""
        cases = {
            'I am glad this happened': 'joy',
            'I am really mad about this': 'anger',
            'I feel disgusted just hearing about this': 'disgust',
            'I am so sad about this': 'sadness',
            'I am really afraid that this will happen': 'fear',
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(emotion_detector(text)['dominant_emotion'], expected)


if __name__ == '__main__':
    unittest.main()
