from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
import random

class RouletteApp(App):
    def build(self):
        self.layout = BoxLayout(orientation="vertical", padding=20, spacing=20)
        self.label = Label(text="Нажми кнопку, чтобы крутить рулетку", font_size=24)
        self.button = Button(text="🎰 Крутить", font_size=24, on_press=self.spin)
        self.layout.add_widget(self.label)
        self.layout.add_widget(self.button)
        return self.layout

    def spin(self, instance):
        number = random.randint(0, 36)
        self.label.text = f"Выпало число: {number}"

if __name__ == "__main__":
    RouletteApp().run()
