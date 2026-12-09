import os, threading, requests
from kivy.app import App
from kivy.lang import Builder
from kivy.clock import Clock
from kivy.properties import StringProperty
from kivy.uix.popup import Popup
from kivy.uix.label import Label

API_BASE_URL = "https://YOUR-HTTPS-BACKEND.example.com"
KV = """
BoxLayout:
    orientation: "vertical"
    padding: "16dp"
    spacing: "10dp"
    canvas.before:
        Color:
            rgba: .055,.065,.11,1
        Rectangle:
            pos: self.pos
            size: self.size
    Label:
        text: "AI PHOTO STUDIO"
        bold: True
        font_size: "24sp"
        color: .78,.7,1,1
        size_hint_y: None
        height: "48dp"
    Label:
        text: app.subtitle
        size_hint_y: None
        height: "32dp"
    BoxLayout:
        size_hint_y: None
        height: "44dp"
        Button:
            text: "தமிழ்"
            on_release: app.set_lang("ta")
        Button:
            text: "English"
            on_release: app.set_lang("en")
    TextInput:
        id: prompt
        hint_text: app.hint
        multiline: True
        size_hint_y: .25
    Button:
        text: app.upload_label
        size_hint_y: None
        height: "48dp"
        on_release: app.pick()
    Label:
        text: app.file_label
        size_hint_y: None
        height: "26dp"
    Button:
        text: app.generate_label
        size_hint_y: None
        height: "54dp"
        on_release: app.generate()
    Label:
        text: app.status
        size_hint_y: None
        height: "42dp"
    Image:
        id: result
        allow_stretch: True
        keep_ratio: True
"""
class Studio(App):
    subtitle = StringProperty("கற்பனையான Adult Fashion & Glamour படங்கள்")
    hint = StringProperty("உங்கள் படத்தை விவரிக்கவும்...")
    upload_label = StringProperty("புகைப்படத்தைத் தேர்வு செய்")
    generate_label = StringProperty("படத்தை உருவாக்கு")
    file_label = StringProperty("படம் தேர்வு செய்யப்படவில்லை")
    status = StringProperty("தயார்")
    image_path = None
    lang = "ta"

    def build(self):
        return Builder.load_string(KV)

    def set_lang(self, lang):
        self.lang = lang
        if lang == "ta":
            self.subtitle, self.hint = "கற்பனையான Adult Fashion & Glamour படங்கள்", "உங்கள் படத்தை விவரிக்கவும்..."
            self.upload_label, self.generate_label = "புகைப்படத்தைத் தேர்வு செய்", "படத்தை உருவாக்கு"
        else:
            self.subtitle, self.hint = "Fictional adult fashion & glamour images", "Describe your image..."
            self.upload_label, self.generate_label = "Choose photo", "Generate image"

    def pick(self):
        try:
            from plyer import filechooser
            filechooser.open_file(on_selection=self.picked, filters=[("Images", "*.png", "*.jpg", "*.jpeg", "*.webp")])
        except Exception as e:
            self.status = "File picker error: " + str(e)[:100]

    def picked(self, files):
        if files:
            self.image_path = files[0]
            self.file_label = os.path.basename(self.image_path)

    def generate(self):
        prompt = self.root.ids.prompt.text.strip()
        if len(prompt) < 4:
            self.status = "Prompt எழுதவும் / Enter a prompt"
            return
        if "YOUR-HTTPS-BACKEND" in API_BASE_URL:
            self.status = "Set backend URL in main.py first."
            return
        self.status = "உருவாக்கப்படுகிறது... / Generating..."
        threading.Thread(target=self.request_image, args=(prompt,), daemon=True).start()

    def request_image(self, prompt):
        try:
            data, files, handle = {"prompt": prompt}, None, None
            if self.image_path:
                handle = open(self.image_path, "rb")
                files = {"image": (os.path.basename(self.image_path), handle)}
            r = requests.post(API_BASE_URL.rstrip("/") + "/generate", data=data, files=files, timeout=300)
            if handle: handle.close()
            if r.status_code != 200:
                raise RuntimeError(r.text[:250])
            out = os.path.join(self.user_data_dir, "generated.png")
            with open(out, "wb") as f: f.write(r.content)
            Clock.schedule_once(lambda dt: self.show_result(out), 0)
        except Exception as e:
            msg = str(e)
            Clock.schedule_once(lambda dt: setattr(self, "status", "Error: " + msg[:150]), 0)

    def show_result(self, path):
        self.root.ids.result.source = path
        self.root.ids.result.reload()
        self.status = "முடிந்தது! / Complete!"

if __name__ == "__main__":
    Studio().run()
