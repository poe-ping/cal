from dataclasses import field
import math
import flet as ft


@ft.control
class CalcButton(ft.Button):
    expand: int = field(default_factory=lambda: 1)


@ft.control
class DigitButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_24
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.ORANGE
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ExtraActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.BLUE_GREY_100
    color: ft.Colors = ft.Colors.BLACK


@ft.control
class SciButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.BLUE_GREY_100
    color: ft.Colors = ft.Colors.BLACK


@ft.control
class CalculatorApp(ft.Container):
    def init(self):
        self.reset()
        self.width = 850
        self.bgcolor = ft.Colors.BLACK
        self.border_radius = ft.BorderRadius.all(20)
        self.padding = 30
        self.result = ft.Text(value="0", color=ft.Colors.WHITE, size=20)
        self.exp = ft.Text(value="", color=ft.Colors.GREY)
        self.symbols = {"+": "+", "-": "-", "*": "*", "/": "÷"}

        # 科学計算ボタン: ボタンの文字 -> 計算する関数
        self.sci_functions = {
            "sin": lambda x: math.sin(math.radians(x)),
            "cos": lambda x: math.cos(math.radians(x)),
            "tan": lambda x: math.tan(math.radians(x)),
            "ln": lambda x: math.log(x),        # 自然対数
            "log": lambda x: math.log10(x),     # 常用対数
            "√": lambda x: math.sqrt(x),        # 平方根
            "x²": lambda x: x ** 2,             # 2乗
            "e^x": lambda x: math.exp(x),       # 指数関数
        }

        self.content = ft.Column(
            controls=[
                ft.Row(controls=[self.exp], alignment=ft.MainAxisAlignment.END),
                ft.Row(controls=[self.result], alignment=ft.MainAxisAlignment.END),
                ft.Row(
                    controls=[
                        ExtraActionButton(content="AC", on_click=self.button_clicked),
                        ExtraActionButton(content="+/-", on_click=self.button_clicked),
                        ExtraActionButton(content="%", on_click=self.button_clicked),
                        ActionButton(content="/", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        SciButton(content="sin", on_click=self.button_clicked),
                        SciButton(content="cos", on_click=self.button_clicked),
                        SciButton(content="tan", on_click=self.button_clicked),
                        DigitButton(content="7", on_click=self.button_clicked),
                        DigitButton(content="8", on_click=self.button_clicked),
                        DigitButton(content="9", on_click=self.button_clicked),
                        ActionButton(content="*", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        SciButton(content="ln", on_click=self.button_clicked),
                        SciButton(content="log", on_click=self.button_clicked),
                        SciButton(content="√", on_click=self.button_clicked),
                        DigitButton(content="4", on_click=self.button_clicked),
                        DigitButton(content="5", on_click=self.button_clicked),
                        DigitButton(content="6", on_click=self.button_clicked),
                        ActionButton(content="-", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        SciButton(content="x²", on_click=self.button_clicked),
                        SciButton(content="e^x", on_click=self.button_clicked),
                        SciButton(content="π", on_click=self.button_clicked),
                        DigitButton(content="1", on_click=self.button_clicked),
                        DigitButton(content="2", on_click=self.button_clicked),
                        DigitButton(content="3", on_click=self.button_clicked),
                        ActionButton(content="+", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="0", expand=2, on_click=self.button_clicked),
                        DigitButton(content=".", on_click=self.button_clicked),
                        ActionButton(content="=", on_click=self.button_clicked),
                    ]
                ),
            ]
        )

    def button_clicked(self, e):
        data = e.control.content
        print(f"Button clicked with data = {data}")

        if self.result.value == "Error" or data == "AC":
            self.result.value = "0"
            self.exp.value = ""
            self.reset()

        elif data in ("1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "."):
            if self.new_operand or self.result.value == "0":
                # 新しい数字の入力を始める
                self.result.value = "0." if data == "." else data
                self.new_operand = False
            elif data == "." and "." in self.result.value:
                pass  # 小数点は2回入力させない
            else:
                self.result.value = self.result.value + data

        elif data in ("+", "-", "*", "/"):
            result = self.calculate(
                self.operand1, float(self.result.value), self.operator
            )
            self.result.value = str(result)
            self.operator = data
            if result == "Error":
                self.operand1 = 0
            else:
                self.operand1 = float(result)
                self.exp.value = f"{self.format_number(self.operand1)}{self.symbols[data]}"
                self.new_operand = True

        elif data == "=":
            self.exp.value = (
                f"{self.format_number(self.operand1)}"
                f"{self.symbols[self.operator]} {self.result.value}="
            )
            result = self.calculate(
                self.operand1, float(self.result.value), self.operator
            )
            self.result.value = str(result)
            self.reset()

        elif data == "%":
            self.result.value = str(self.format_number(float(self.result.value) / 100))
            self.reset()

        elif data == "+/-":
            if float(self.result.value) > 0:
                self.result.value = "-" + str(self.result.value)
            elif float(self.result.value) < 0:
                self.result.value = str(
                    self.format_number(abs(float(self.result.value)))
                )

        elif data == "π":
            self.exp.value = "π"
            self.result.value = str(self.format_number(math.pi))
            self.new_operand = True

        elif data in self.sci_functions:
            try:
                x = float(self.result.value)
                value = self.sci_functions[data](x)
                self.exp.value = f"{data}({self.format_number(x)})"
                self.result.value = str(self.format_number(value))
            except (ValueError, OverflowError):
                # 例: log(0), √(-1), e^1000 など
                self.result.value = "Error"
            self.new_operand = True

        self.update()

    def format_number(self, num):
        num = round(num, 10)  # sin(180) が 1.2e-16 になるのを防ぐ
        if num % 1 == 0:
            return int(num)
        else:
            return num

    def calculate(self, operand1, operand2, operator):
        if operator == "+":
            return self.format_number(operand1 + operand2)

        elif operator == "-":
            return self.format_number(operand1 - operand2)

        elif operator == "*":
            return self.format_number(operand1 * operand2)

        elif operator == "/":
            if operand2 == 0:
                return "Error"
            else:
                return self.format_number(operand1 / operand2)

    def reset(self):
        self.operator = "+"
        self.operand1 = 0
        self.new_operand = True


def main(page: ft.Page):
    page.title = "Appleの電卓のパクリ"
    calc = CalculatorApp()
    page.add(calc)


if __name__ == "__main__":
    ft.run(main)