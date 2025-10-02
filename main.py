from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.popup import Popup
from kivy.uix.filechooser import FileChooserIconView

class BackgroundApp(App):
    def build(self):
        layout = FloatLayout()

        # Background image widget
        self.bg = Image(size_hint=(1, 1))
        layout.add_widget(self.bg)

        # Button to change background
        change_btn = Button(text="Change Background",
                            size_hint=(0.3, 0.1),
                            pos_hint={'x': 0.35, 'y': 0.85})
        change_btn.bind(on_press=self.open_filechooser)
        layout.add_widget(change_btn)

        return layout

    def open_filechooser(self, instance):
       

        def set_bg(instance):
            
            pass

BackgroundApp().run()
