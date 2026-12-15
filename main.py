#!/usr/bin/env python3
"""
Kivy WebView launcher for the 3D Action RPG.
Loads the local index.html in a fullscreen WebView.
"""
import os
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.webview import WebView
from kivy.core.window import Window

# Android fullscreen
try:
    from android import activity
    from jnius import autoclass
    Window.fullscreen = 'auto'
    View = autoclass('android.view.View')
    activity.getWindow().getDecorView().setSystemUiVisibility(
        View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
    )
except Exception:
    pass


class RPGWebView(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        # Load local index.html
        base_dir = os.path.dirname(os.path.abspath(__file__))
        html_path = f"file://{base_dir}/index.html"
        self.webview = WebView(url=html_path)
        self.add_widget(self.webview)


class RPGApp(App):
    def build(self):
        self.title = 'Aether RPG'
        return RPGWebView()


if __name__ == '__main__':
    RPGApp().run()