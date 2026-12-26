
import json
import os
from datetime import datetime

from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView


class TikTokBooster(App):

    def build(self):
        self.title = "TikTok Booster"
        self.file = os.path.join(self.user_data_dir, "orders.json")

        root = BoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(10)
        )

        root.add_widget(Label(
            text="[b]TIKTOK BOOSTER[/b]",
            markup=True,
            font_size="25sp",
            size_hint_y=None,
            height=dp(50)
        ))

        root.add_widget(Label(
            text="Personal Edition | Free",
            size_hint_y=None,
            height=dp(25)
        ))

        self.username = TextInput(
            hint_text="TikTok username",
            multiline=False,
            size_hint_y=None,
            height=dp(48)
        )
        root.add_widget(self.username)

        self.service = Spinner(
            text="Choose Service",
            values=("Followers", "Video Views", "Likes", "Shares"),
            size_hint_y=None,
            height=dp(48)
        )
        root.add_widget(self.service)

        self.video = TextInput(
            hint_text="Video URL (if applicable)",
            multiline=False,
            size_hint_y=None,
            height=dp(48)
        )
        root.add_widget(self.video)

        self.quantity = Spinner(
            text="Choose Quantity",
            values=("100", "500", "1000", "5000", "10000", "50000"),
            size_hint_y=None,
            height=dp(48)
        )
        root.add_widget(self.quantity)

        button = Button(
            text="SAVE REQUEST",
            size_hint_y=None,
            height=dp(50)
        )
        button.bind(on_press=self.save_request)
        root.add_widget(button)

        self.status = Label(
            text="Requests are saved locally only",
            size_hint_y=None,
            height=dp(40)
        )
        root.add_widget(self.status)

        root.add_widget(Label(
            text="[b]REQUEST HISTORY[/b]",
            markup=True,
            size_hint_y=None,
            height=dp(35)
        ))

        self.history = Label(
            text="No requests yet",
            size_hint_y=None,
            halign="left",
            valign="top"
        )

        self.history.bind(
            texture_size=lambda obj, size:
            setattr(obj, "height", size[1] + dp(20))
        )

        scroll = ScrollView()
        scroll.add_widget(self.history)
        root.add_widget(scroll)

        self.refresh_history()
        return root

    def load_orders(self):
        if not os.path.exists(self.file):
            return []

        try:
            with open(self.file, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []

    def save_request(self, instance):
        username = self.username.text.strip()
        service = self.service.text
        quantity = self.quantity.text
        video = self.video.text.strip()

        if not username:
            self.status.text = "Enter username first"
            return

        if service == "Choose Service":
            self.status.text = "Choose a service"
            return

        if quantity == "Choose Quantity":
            self.status.text = "Choose quantity"
            return

        if service != "Followers" and not video:
            self.status.text = "Enter video URL"
            return

        orders = self.load_orders()

        orders.append({
            "username": username,
            "service": service,
            "quantity": quantity,
            "video": video,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "status": "Saved locally - no provider connected"
        })

        with open(self.file, "w", encoding="utf-8") as f:
            json.dump(orders, f, ensure_ascii=False, indent=2)

        self.status.text = "Request saved successfully"
        self.refresh_history()

    def refresh_history(self):
        orders = self.load_orders()

        if not orders:
            self.history.text = "No requests yet"
            return

        lines = []

        for order in reversed(orders):
            lines.append(
                f"{order['username']} | {order['service']}\n"
                f"Quantity: {order['quantity']}\n"
                f"Date: {order['date']}\n"
                f"Status: {order['status']}\n"
                "------------------------"
            )

        self.history.text = "\n".join(lines)


if __name__ == "__main__":
    TikTokBooster().run()
