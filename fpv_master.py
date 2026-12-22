
# ==================================================
# FPV MASTER ASSISTANT PRO 3.0
# Android GUI / Kivy
# Language: Russian
# ==================================================

__version__ = "3.0"

import os
import json
from datetime import datetime

from kivy.app import App
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.graphics import Color, RoundedRectangle


# ---------- НАСТРОЙКИ ----------

BG = (0.055, 0.075, 0.10, 1)
PANEL = (0.10, 0.14, 0.18, 1)
GREEN = (0.20, 0.85, 0.55, 1)
WHITE = (0.94, 0.96, 0.98, 1)
GRAY = (0.65, 0.72, 0.78, 1)

HISTORY_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "fpv_master_history.json"
)


# ---------- ИСТОРИЯ ----------

def save_history(category, message):
    records = []

    try:
        if os.path.exists(HISTORY_FILE):
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                records = json.load(f)

        if not isinstance(records, list):
            records = []

    except (OSError, ValueError):
        records = []

    records.append({
        "date": datetime.now().strftime("%d.%m.%Y %H:%M"),
        "category": category,
        "message": message
    })

    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(records, f, ensure_ascii=False, indent=2)
    except OSError:
        pass


def get_history():
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            result = json.load(f)
        return result if isinstance(result, list) else []
    except (OSError, ValueError):
        return []


# ---------- ПРИЛОЖЕНИЕ ----------

class FPVMaster(App):

    def build(self):
        self.title = "FPV MASTER PRO 3.0"
        Window.clearcolor = BG

        self.root_layout = BoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(9)
        )

        self.header = Label(
            text="[b]FPV MASTER[/b]\n[color=45DDA0]ASSISTANT PRO 3.0[/color]",
            markup=True,
            font_size="23sp",
            size_hint_y=None,
            height=dp(76)
        )

        self.root_layout.add_widget(self.header)

        self.content = BoxLayout(
            orientation="vertical",
            spacing=dp(8)
        )

        self.root_layout.add_widget(self.content)

        self.show_home()
        return self.root_layout

    # ---------- ЭЛЕМЕНТЫ ИНТЕРФЕЙСА ----------

    def label(self, text, size=16, color=WHITE, height=42):
        return Label(
            text=text,
            markup=True,
            color=color,
            font_size=f"{size}sp",
            size_hint_y=None,
            height=dp(height),
            halign="left",
            valign="middle",
            text_size=(Window.width - dp(45), None)
        )

    def button(self, text, callback, color=PANEL):
        btn = Button(
            text=text,
            font_size="16sp",
            color=WHITE,
            background_normal="",
            background_down="",
            background_color=color,
            size_hint_y=None,
            height=dp(53)
        )
        btn.bind(on_release=callback)
        return btn

    def field(self, hint):
        return TextInput(
            hint_text=hint,
            multiline=False,
            font_size="17sp",
            size_hint_y=None,
            height=dp(49),
            padding=(dp(12), dp(12)),
            background_color=PANEL,
            foreground_color=WHITE,
            hint_text_color=GRAY,
            cursor_color=GREEN
        )

    def clear(self, title):
        self.content.clear_widgets()
        self.content.add_widget(
            self.label("[b]" + title + "[/b]", 19, GREEN, 48)
        )

    def scroll(self):
        scroll = ScrollView(
            do_scroll_x=False,
            bar_width=dp(4)
        )
        layout = BoxLayout(
            orientation="vertical",
            spacing=dp(8),
            size_hint_y=None,
            padding=(0, dp(5))
        )
        layout.bind(minimum_height=layout.setter("height"))
        scroll.add_widget(layout)
        self.content.add_widget(scroll)
        return layout

    def show_result(self, title, message):
        box = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(12)
        )

        box.add_widget(Label(
            text=title,
            font_size="19sp",
            color=GREEN,
            size_hint_y=None,
            height=dp(40)
        ))

        text = TextInput(
            text=message,
            readonly=True,
            multiline=True,
            font_size="15sp",
            background_color=BG,
            foreground_color=WHITE
        )
        box.add_widget(text)

        close = self.button("ЗАКРЫТЬ", lambda *_: popup.dismiss())
        box.add_widget(close)

        popup = Popup(
            title="FPV MASTER PRO",
            content=box,
            size_hint=(0.92, 0.72)
        )
        popup.open()

    # ---------- ГЛАВНОЕ МЕНЮ ----------

    def show_home(self, *_):
        self.clear("ГЛАВНОЕ МЕНЮ")
        layout = self.scroll()

        layout.add_widget(self.label(
            "Карманный помощник FPV-мастера",
            14, GRAY, 38
        ))

        items = [
            ("🔍  ИНТЕЛЛЕКТУАЛЬНАЯ ДИАГНОСТИКА", self.diagnostics),
            ("🔋  АККУМУЛЯТОРЫ LiPo 2S–12S", self.battery),
            ("⚡  РАСЧЁТ МОЩНОСТИ", self.power),
            ("🧮  ЗАКОН ОМА", self.ohms),
            ("💻  BETAF​​LIGHT CLI", self.betaflight),
            ("🔧  ESC И МОТОРЫ", self.motors),
            ("📡  RX / ELRS", self.receiver),
            ("📹  VTX / OSD / КАМЕРА", self.video),
            ("📋  КАРТОЧКА РЕМОНТА", self.repair),
            ("📚  СПРАВОЧНИК FPV", self.reference),
            ("🗂  ИСТОРИЯ РАБОТ", self.history)
        ]

        for title, action in items:
            layout.add_widget(self.button(title, action))

        layout.add_widget(self.label(
            "OFFLINE MODE • VERSION 3.0",
            12, GREEN, 32
        ))

    # ---------- АККУМУЛЯТОРЫ ----------

    def battery(self, *_):
        self.clear("АККУМУЛЯТОРЫ LiPo")
        layout = self.scroll()

        layout.add_widget(self.label("Количество банок: 2S–12S"))
        cells = self.field("Например: 6")
        layout.add_widget(cells)

        layout.add_widget(self.label("Ёмкость аккумулятора (mAh)"))
        capacity = self.field("Например: 1500")
        layout.add_widget(capacity)

        def calculate(*args):
            try:
                s = int(cells.text)
                mah = float(capacity.text.replace(",", "."))

                if not 2 <= s <= 12 or mah <= 0:
                    raise ValueError

                nominal = s * 3.7
                maximum = s * 4.2
                energy = nominal * mah / 1000

                result = (
                    f"Конфигурация: {s}S\n"
                    f"Номинальное напряжение: {nominal:.2f} V\n"
                    f"Полный заряд: {maximum:.2f} V\n"
                    f"Ёмкость: {mah:.0f} mAh\n"
                    f"Энергия: {energy:.2f} Wh\n\n"
                    "Обычный LiPo: максимум 4.20 V на банку.\n"
                    "Заряжай с балансировкой."
                )

                save_history("Аккумулятор", result)
                self.show_result("РЕЗУЛЬТАТ", result)

            except ValueError:
                self.show_result(
                    "ОШИБКА",
                    "Проверь количество банок и ёмкость."
                )

        layout.add_widget(self.button("РАССЧИТАТЬ", calculate))

        layout.add_widget(self.button("← НАЗАД", self.show_home))

    # ---------- МОЩНОСТЬ ----------

    def power(self, *_):
        self.clear("РАСЧЁТ МОЩНОСТИ")
        layout = self.scroll()

        voltage = self.field("Напряжение в V")
        current = self.field("Ток в A")

        layout.add_widget(voltage)
        layout.add_widget(current)

        def calculate(*args):
            try:
                v = float(voltage.text.replace(",", "."))
                a = float(current.text.replace(",", "."))

                if v < 0 or a < 0:
                    raise ValueError

                result = f"Мощность: {v*a:.2f} W"
                save_history("Мощность", result)
                self.show_result("РЕЗУЛЬТАТ", result)

            except ValueError:
                self.show_result("ОШИБКА", "Проверь введённые числа.")

        layout.add_widget(self.button("РАССЧИТАТЬ", calculate))
        layout.add_widget(self.button("← НАЗАД", self.show_home))

    # ---------- ЗАКОН ОМА ----------

    def ohms(self, *_):
        self.clear("ЗАКОН ОМА")
        layout = self.scroll()

        voltage = self.field("Напряжение (V)")
        resistance = self.field("Сопротивление (Ohm)")

        layout.add_widget(voltage)
        layout.add_widget(resistance)

        def calculate(*args):
            try:
                v = float(voltage.text.replace(",", "."))
                r = float(resistance.text.replace(",", "."))

                if v < 0 or r <= 0:
                    raise ValueError

                i = v / r
                p = v * i

                result = (
                    f"Ток: {i:.3f} A\n"
                    f"Мощность: {p:.2f} W"
                )

                save_history("Закон Ома", result)
                self.show_result("РЕЗУЛЬТАТ", result)

            except ValueError:
                self.show_result("ОШИБКА", "Проверь введённые числа.")

        layout.add_widget(self.button("РАССЧИТАТЬ", calculate))
        layout.add_widget(self.button("← НАЗАД", self.show_home))

    # ---------- ДИАГНОСТИКА ----------

    def diagnostics(self, *_):
        self.clear("ВЫБОР НЕИСПРАВНОСТИ")
        layout = self.scroll()

        cases = [
            ("Дрон не армится", [
                "Сними пропеллеры.",
                "Подключи Betaflight и введи status в CLI.",
                "Проверь arming disable flags.",
                "Проверь каналы в Receiver.",
                "Проверь режим ARM и AUX.",
                "Проверь failsafe и датчики."
            ]),
            ("Нет изображения", [
                "Отключи питание перед осмотром пайки.",
                "Проверь камеру и её питание.",
                "Проверь видеопровод.",
                "Проверь питание VTX.",
                "Проверь частоту VTX и очков.",
                "Проверь антенну VTX."
            ]),
            ("Зависает OSD", [
                "Определи, зависает ли также изображение камеры.",
                "Проверь питание FC.",
                "Проверь соединения камеры и VTX.",
                "Проверь MSP и UART для цифровой системы.",
                "Проверь настройки OSD.",
                "Проверь логи."
            ]),
            ("Не работает RX / ELRS", [
                "Проверь питание и GND.",
                "Осмотри пайку RX.",
                "Проверь UART и протокол.",
                "Проверь Binding.",
                "Проверь каналы в Receiver.",
                "Проверь качество связи."
            ]),
            ("Не вращается мотор", [
                "Отключи аккумулятор, сними пропеллеры.",
                "Проверь свободное вращение.",
                "Осмотри три фазных провода.",
                "Сравни фазы одинаковых моторов.",
                "Проверь ESC и сигнал управления."
            ]),
            ("Проблема ESC", [
                "Отключи аккумулятор.",
                "Осмотри плату на повреждения.",
                "Проверь питание и пайку.",
                "Проверь отсутствие короткого замыкания.",
                "Проверь протокол управления ESC."
            ]),
            ("Подозрение на КЗ", [
                "Немедленно отключи аккумулятор.",
                "Не подключай питание повторно.",
                "На обесточенной плате измерь BAT+ — GND.",
                "Проверь мостики припоя.",
                "Осмотри FC, ESC и конденсаторы.",
                "Не включай плату до устранения причины."
            ])
        ]

        for title, steps in cases:
            layout.add_widget(
                self.button(title, lambda _, t=title, s=steps:
                            self.start_diagnostic(t, s))
            )

        layout.add_widget(self.button("← НАЗАД", self.show_home))

    def start_diagnostic(self, title, steps):
        self.clear("ДИАГНОСТИКА")
        self.step_title = title
        self.steps = steps
        self.step_index = 0
        self.diagnostic_answers = []
        self.diagnostic_layout()

    def diagnostic_layout(self):
        self.content.clear_widgets()
        layout = self.scroll()

        step = self.steps[self.step_index]

        layout.add_widget(self.label(
            f"{self.step_title}\nШаг {self.step_index+1} из {len(self.steps)}",
            18, GREEN, 65
        ))

        layout.add_widget(self.label(step, 16, WHITE, 100))

        layout.add_widget(self.button(
            "ПРОВЕРЕНО",
            self.next_step,
            GREEN
        ))

        layout.add_widget(self.button(
            "ОБНАРУЖЕНА ПРОБЛЕМА",
            self.found_problem
        ))

        layout.add_widget(self.button(
            "← НАЗАД В МЕНЮ",
            self.show_home
        ))

    def next_step(self, *_):
        self.diagnostic_answers.append("Проверено")
        self.step_index += 1

        if self.step_index >= len(self.steps):
            self.finish_diagnostic()
        else:
            self.diagnostic_layout()

    def found_problem(self, *_):
        self.diagnostic_answers.append(
            "На этом этапе обнаружена проблема"
        )
        self.finish_diagnostic()

    def finish_diagnostic(self):
        result = (
            self.step_title + "\n\n" +
            "\n".join(
                f"{i+1}. {x}"
                for i, x in enumerate(self.diagnostic_answers)
            )
        )

        save_history("Диагностика", result)

        self.content.clear_widgets()
        self.content.add_widget(self.label(
            "ДИАГНОСТИКА ЗАВЕРШЕНА",
            19, GREEN, 60
        ))
        self.content.add_widget(self.label(
            result, 14, WHITE, 200
        ))
        self.content.add_widget(self.button(
            "В ГЛАВНОЕ МЕНЮ",
            self.show_home
        ))

    # ---------- BETAF​​LIGHT ----------

    def betaflight(self, *_):
        self.clear("BETAF​​LIGHT CLI")
        layout = self.scroll()

        commands = [
            ("version", "Версия прошивки"),
            ("status", "Состояние контроллера"),
            ("diff all", "Изменения настроек"),
            ("dump all", "Полная конфигурация"),
            ("tasks", "Нагрузка процессора"),
            ("resource", "Назначение ресурсов"),
            ("serial", "UART"),
            ("help", "Список команд")
        ]

        for command, description in commands:
            layout.add_widget(self.button(
                command + " — " + description,
                lambda _, c=command: self.show_result(
                    "BETAF​​LIGHT",
                    "Команда: " + c +
                    "\n\nВведи её в Betaflight CLI вручную."
                )
            ))

        layout.add_widget(self.button("← НАЗАД", self.show_home))

    # ---------- ESC / МОТОРЫ ----------

    def motors(self, *_):
        self.show_result(
            "ESC И МОТОРЫ",
            "1. Отключи аккумулятор.\n"
            "2. Сними пропеллеры.\n"
            "3. Осмотри пайку трёх фаз.\n"
            "4. Проверь свободное вращение.\n"
            "5. Сравни сопротивление фаз одинаковых моторов.\n"
            "6. Проверь ESC и сигнал управления.\n\n"
            "Не подключай питание при подозрении на КЗ."
        )

    # ---------- RX ----------

    def receiver(self, *_):
        self.show_result(
            "RX / ELRS",
            "Проверь:\n"
            "• Питание RX и GND\n"
            "• TX/RX и UART\n"
            "• Serial RX\n"
            "• Протокол приёмника\n"
            "• Binding\n"
            "• Каналы в Receiver\n"
            "• Качество связи и failsafe"
        )

    # ---------- ВИДЕО ----------

    def video(self, *_):
        self.show_result(
            "VTX / OSD / КАМЕРА",
            "Проверь:\n"
            "• Питание камеры\n"
            "• Видеосигнал\n"
            "• Питание VTX\n"
            "• Антенну VTX\n"
            "• Частоту и канал\n"
            "• MSP и UART для цифровой системы\n"
            "• Настройки OSD\n\n"
            "Не включай VTX без подходящей антенны."
        )

    # ---------- КАРТОЧКА РЕМОНТА ----------

    def repair(self, *_):
        self.clear("КАРТОЧКА РЕМОНТА")
        layout = self.scroll()

        model = self.field("Модель дрона")
        problem = self.field("Неисправность")
        work = self.field("Выполненная работа")
        result = self.field("Результат")

        for item in (model, problem, work, result):
            layout.add_widget(item)

        def save(*args):
            values = [
                model.text,
                problem.text,
                work.text,
                result.text
            ]

            if not all(values):
                self.show_result("ОШИБКА", "Заполни все поля.")
                return

            message = (
                f"Дрон: {values[0]}\n"
                f"Неисправность: {values[1]}\n"
                f"Работа: {values[2]}\n"
                f"Результат: {values[3]}"
            )

            save_history("Ремонт", message)
            self.show_result("СОХРАНЕНО", message)

        layout.add_widget(self.button("СОХРАНИТЬ РЕМОНТ", save))
        layout.add_widget(self.button("← НАЗАД", self.show_home))

    # ---------- СПРАВОЧНИК ----------

    def reference(self, *_):
        self.show_result(
            "СПРАВОЧНИК FPV",
            "FC — полётный контроллер\n"
            "ESC — регулятор оборотов\n"
            "RX — радиоприёмник\n"
            "VTX — видеопередатчик\n"
            "OSD — экранная информация\n"
            "BEC — преобразователь напряжения\n"
            "UART — последовательный интерфейс\n"
            "MSP — протокол обмена с FC\n"
            "ELRS — ExpressLRS\n"
            "LiPo — литий-полимерный аккумулятор"
        )

    # ---------- ИСТОРИЯ ----------

    def history(self, *_):
        self.clear("ИСТОРИЯ РЕМОНТОВ")
        layout = self.scroll()

        records = get_history()

        if not records:
            layout.add_widget(self.label(
                "История пока пустая.",
                15, GRAY, 60
            ))
        else:
            for item in reversed(records[-50:]):
                text = (
                    item.get("date", "") + "\n"
                    + item.get("category", "") + "\n"
                    + item.get("message", "")
                )

                layout.add_widget(self.label(
                    text, 13, WHITE, 105
                ))

        layout.add_widget(self.button("← НАЗАД", self.show_home))


if __name__ == "__main__":
    FPVMaster().run()
