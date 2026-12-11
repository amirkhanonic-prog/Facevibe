from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

tweets = [
    ("@amir", "FaceVibe aa gaya! Ab yahin tweet karenge 🔥"),
    ("@vibe_queen", "Purana Twitter wali feeling wapas! 😎"),
]

class TweetBox(BoxLayout):
    def __init__(self, user, text, **kwargs):
        super().__init__(orientation='vertical', size_hint_y=None, height=110, padding=10, spacing=5, **kwargs)
        self.likes = 0
        self.add_widget(Label(text=user, bold=True, halign='left', size_hint_y=None, height=20))
        self.add_widget(Label(text=text, halign='left', valign='top', size_hint_y=None, height=40))
        btns = BoxLayout(size_hint_y=None, height=30, spacing=10)
        self.like_btn = Button(text="❤️ 0")
        self.like_btn.bind(on_press=self.like)
        rt = Button(text="🔁 Retweet")
        rt.bind(on_press=lambda x: setattr(rt, 'text', '🔁 Done'))
        rp = Button(text="💬 Reply")
        btns.add_widget(self.like_btn); btns.add_widget(rt); btns.add_widget(rp)
        self.add_widget(btns)
    def like(self, x):
        self.likes += 1
        self.like_btn.text = f"❤️ {self.likes}"

class FaceVibeApp(App):
    def build(self):
        main = BoxLayout(orientation='vertical')
        main.add_widget(Label(text="FaceVibe", font_size=30, bold=True, size_hint=(1, 0.1), color=(0, 0.6, 1, 1)))
        self.feed_layout = BoxLayout(orientation='vertical', size_hint_y=None, spacing=5)
        self.feed_layout.bind(minimum_height=self.feed_layout.setter('height'))
        for u, t in reversed(tweets):
            self.feed_layout.add_widget(TweetBox(u, t))
        scroll = ScrollView()
        scroll.add_widget(self.feed_layout)
        main.add_widget(scroll)
        bottom = BoxLayout(size_hint=(1, 0.2), padding=10, spacing=10)
        self.input = TextInput(hint_text="Kya ho raha hai?", multiline=False)
        post = Button(text="Tweet 🚀", size_hint=(0.3, 1))
        post.bind(on_press=self.post_tweet)
        bottom.add_widget(self.input); bottom.add_widget(post)
        main.add_widget(bottom)
        return main
    def post_tweet(self, x):
        text = self.input.text.strip()
        if text:
            self.feed_layout.add_widget(TweetBox("@tum", text), index=0)
            self.input.text = ""
FaceVibeApp().run()
