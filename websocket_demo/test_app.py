import unittest

from app import app, socketio


class SocketRoomTests(unittest.TestCase):
    def setUp(self):
        self.first = socketio.test_client(app)
        self.second = socketio.test_client(app)

    def tearDown(self):
        self.first.disconnect()
        self.second.disconnect()

    def test_chat_message_is_broadcast_to_both_clients(self):
        self.first.emit("join_classroom", {"name": "Alex"})
        self.second.emit("join_classroom", {"name": "Sam"})
        self.first.get_received()
        self.second.get_received()

        self.first.emit("chat_message", {"text": "Hello, room!"})

        first_events = self.first.get_received()
        second_events = self.second.get_received()
        first_message = next(event for event in first_events if event["name"] == "chat_message")
        second_message = next(event for event in second_events if event["name"] == "chat_message")
        self.assertEqual(first_message["args"][0]["text"], "Hello, room!")
        self.assertEqual(second_message["args"][0]["name"], "Alex")

    def test_unjoined_client_cannot_send_a_chat_message(self):
        self.first.emit("chat_message", {"text": "Not joined yet"})

        events = self.first.get_received()
        error = next(event for event in events if event["name"] == "demo_error")
        self.assertEqual(error["args"][0]["message"], "Join the room before sending a message.")


if __name__ == "__main__":
    unittest.main()
