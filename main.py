from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


class StarterApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=24, spacing=16)
        self.label = Label(text="Hello from my Python APK!", font_size="24sp")
        button = Button(text="Tap me", size_hint_y=None, height=120, font_size="20sp")
        button.bind(on_press=self.on_button_tap)
        layout.add_widget(self.label)
        layout.add_widget(button)
        return layout

    def on_button_tap(self, instance):
        self.label.text = "Button tapped!"


if __name__ == "__main__":
    StarterApp().run()
