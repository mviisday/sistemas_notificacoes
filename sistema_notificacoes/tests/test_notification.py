import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import unittest
from main import Notification, NotificationService


class NotificationServiceTests(unittest.TestCase):
    def setUp(self):
        self.service = NotificationService()
        self.notification = Notification(
            "destinatario-teste", "Teste", "Mensagem de teste"
        )

    def test_email_channel(self):
        self.assertTrue(self.service.send("email", self.notification))

    def test_sms_channel(self):
        self.assertTrue(self.service.send("sms", self.notification))

    def test_push_channel(self):
        self.assertTrue(self.service.send("push", self.notification))

    def test_unknown_channel_raises_value_error(self):
        with self.assertRaises(ValueError):
            self.service.send("fax", self.notification)


if __name__ == "__main__":
    unittest.main()
