from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.image import Image
from kivy.clock import Clock
from kivy.core.window import Window
import os
import webbrowser

Window.clearcolor = (0.1, 0.1, 0.12, 1)

class InvestorApp(App):
    def build(self):
        self.title = "Investor Trader Panel"
        self.main_box = BoxLayout(orientation='vertical', padding=20, spacing=15)
        self.show_dashboard()
        return self.main_box

    def show_dashboard(self):
        self.main_box.clear_widgets()
        
        # Title
        title = Label(
            text="INVESTOR TRADER PANEL", 
            font_size='22sp', 
            bold=True, 
            size_hint=(1, None), 
            height=40,
            color=(0, 0.7, 1, 1)
        )
        self.main_box.add_widget(title)
        
        # Gold Card
        gold_title = Label(text="GOLD (XAU/USD) REAL-TIME", font_size='12sp', color=(0.7, 0.7, 0.7, 1), size_hint=(1, None), height=20)
        self.gold_price = Label(text="$2,401.66", font_size='28sp', bold=True, color=(1, 0.8, 0, 1), size_hint=(1, None), height=40)
        self.main_box.add_widget(gold_title)
        self.main_box.add_widget(self.gold_price)

        # Mine Button
        mine_btn = Button(
            text="MINE (30s CHART)", 
            size_hint=(1, None), 
            height=50,
            background_color=(0.2, 0.6, 1, 1)
        )
        mine_btn.bind(on_release=self.start_mining_screen)
        self.main_box.add_widget(mine_btn)

        # Stats Rows
        self.add_stat_row("Current Amount", "$10,500.00")
        self.add_stat_row("Deposit Amount", "$8,000.00")
        self.add_stat_row("Live Equity", "$11,250.50")
        self.add_stat_row("Live Withdrawal", "$2,500.00")

        # Bottom Buttons
        btn_box = BoxLayout(spacing=10, size_hint=(1, None), height=50)
        
        add_funds_btn = Button(text="Add Funds", size_hint=(0.5, 1), background_color=(0, 0.8, 0.4, 1))
        add_funds_btn.bind(on_release=self.show_qr_popup)
        
        rules_btn = Button(text="Rules & Legal PDF", size_hint=(0.5, 1), background_color=(0, 0.7, 0.8, 1))
        rules_btn.bind(on_release=self.open_pdf_file)
        
        btn_box.add_widget(add_funds_btn)
        btn_box.add_widget(rules_btn)
        self.main_box.add_widget(btn_box)

    def add_stat_row(self, label_text, amount_text):
        box = BoxLayout(size_hint=(1, None), height=40)
        lbl = Label(text=label_text, color=(0.7, 0.7, 0.7, 1))
        val = Label(text=amount_text, bold=True, color=(0, 0.8, 0.4, 1), halign="right")
        box.add_widget(lbl)
        box.add_widget(val)
        self.main_box.add_widget(box)

    def show_qr_popup(self, instance):
        img_path = os.path.join(os.path.dirname(__file__), 'qr_code.jpeg')
        if os.path.exists(img_path):
            content = Image(source=img_path)
        else:
            content = Label(text="Deposit Address: 0x71C...4f9")
            
        popup = Popup(title="Deposit Address & QR", content=content, size_hint=(0.8, 0.6))
        popup.open()

    def open_pdf_file(self, instance):
        pdf_path = os.path.join(os.path.dirname(__file__), 'rules.pdf')
        if os.path.exists(pdf_path):
            webbrowser.open(pdf_path)

    def start_mining_screen(self, instance):
        self.main_box.clear_widgets()
        self.timer_seconds = 30
        
        self.status_label = Label(
            text="LIVE CANDLESTICK CHART MINING IN PROGRESS...", 
            font_size='14sp', 
            color=(0, 0.8, 1, 1)
        )
        self.timer_label = Label(
            text=f"Time Remaining: {self.timer_seconds}s", 
            font_size='24sp', 
            bold=True
        )
        
        self.main_box.add_widget(self.status_label)
        self.main_box.add_widget(self.timer_label)
        
        self.mining_event = Clock.schedule_interval(self.update_mining_timer, 1)

    def update_mining_timer(self, dt):
        self.timer_seconds -= 1
        self.timer_label.text = f"Time Remaining: {self.timer_seconds}s"
        
        if self.timer_seconds <= 0:
            Clock.unschedule(self.mining_event)
            self.show_mining_success()

    def show_mining_success(self):
        self.main_box.clear_widgets()
        
        success_label = Label(
            text="SUCCESS!\nYou Have Successfully Made $1", 
            font_size='22sp', 
            bold=True, 
            color=(0, 1, 0, 1),
            halign="center"
        )
        
        back_btn = Button(
            text="Back to Dashboard", 
            size_hint=(1, None), 
            height=50,
            background_color=(0.2, 0.6, 1, 1)
        )
        back_btn.bind(on_release=lambda x: self.show_dashboard())
        
        self.main_box.add_widget(success_label)
        self.main_box.add_widget(back_btn)

if __name__ == '__main__':
    InvestorApp().run()
