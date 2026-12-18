from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from dotenv import load_dotenv
import os
import time

load_dotenv()
signing_secret = os.environ["SLACK_SIGNING_SECRET"]
bot_token = os.environ["SLACK_BOT_TOKEN"]
# client = WebClient(token=bot_token)
app = App(token=bot_token,))

if __name__ == "__main__":
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()
# channel = client.conversations_open(channel="C0AR1TXP1AM")
# client.chat_postMessage(channel="C0AR1TXP1AM", text="Test")#ID for #jake-exploded
