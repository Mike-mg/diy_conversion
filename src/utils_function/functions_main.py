"""File with all functions program"""

from decimal import Decimal as Dec

import flet as ft


class Composition:
    """Composition of product"""

    def __init__(self, page: ft.Page) -> None:

        self.page: ft.Page = page
        self.title: ft.Container = self.title_app()
        self.field_percent: ft.TextField = self.textfield_category(
            "Percent", "", None, self.on_submit_field_percent
        )
        self.field_quantity: ft.TextField = self.textfield_category(
            "Total", "", self.on_click_field_quantity
        )
        self.field_base: ft.TextField = self.textfield_category(
            "Base", "", self.on_click_field_base
        )
        self.field_flavor: ft.TextField = self.textfield_category(
            "Flavor", "", self.on_click_field_flavor
        )
        self.valid_button: ft.FilledButton = self.valid_result()
        self.field_percent.disabled = False

    def title_app(self) -> ft.Container:
        """Title of program"""

        return ft.Container(
            content=ft.Text(
                value="Diy Conversion",
                font_family="EmilysCandy",
                size=30,
                color="white",
            ),
            bgcolor="#8A467F",
            padding=ft.Padding.only(top=5, bottom=5, left=25, right=25),
            border_radius=10,
            border=ft.Border.all(2, "#FFFFFF"),
            margin=ft.Margin.only(bottom=25, top=75),
        )

    def textfield_category(
        self,
        label: str,
        value: str,
        on_click_field: ft.ControlEventHandler[ft.TextField] | None = None,
        change_percent: ft.ControlEventHandler[ft.TextField] | None = None,
    ) -> ft.TextField:
        """Create all text fields"""
        return ft.TextField(
            disabled=True,
            width=175,
            margin=ft.Margin.only(bottom=15),
            label=label,
            value=value,
            color="#FFFFFF",
            bgcolor="#8E4983",
            border=ft.OutlineInputBorder(
                border_radius=15,
                side=ft.BorderSide(width=1, color="#FFFFFF"),
            ),
            cursor_color="#FFFFFF",
            label_style=ft.TextStyle(color="#FFFFFF"),
            keyboard_type=ft.KeyboardType.NUMBER,
            input_filter=ft.NumbersOnlyInputFilter(),
            on_click=on_click_field,
            on_change=change_percent,
        )

    def on_submit_field_percent(self) -> None:
        """Reset all text fields"""
        for field in [self.field_quantity, self.field_base, self.field_flavor]:
            field.disabled = False
            field.value = ""

    def on_click_field_quantity(self) -> None:
        """Reset all text fields [field_base, field_flavor]"""
        for field in [self.field_base, self.field_flavor]:
            field.disabled = True
            field.value = ""

    def on_click_field_base(self) -> None:
        """Reset all text fields [field_quantity, field_flavor]"""
        for field in [self.field_quantity, self.field_flavor]:
            field.disabled = True
            field.value = ""

    def on_click_field_flavor(self) -> None:
        """Reset all text fields [field_quantity, field_base]"""
        for field in [self.field_quantity, self.field_base]:
            field.disabled = True
            field.value = ""

    def modal_error(self) -> None:
        """Show modal error if textfield percent empty"""

        def close_modal() -> None:
            self.page.pop_dialog()

        self.page.show_dialog(
            ft.AlertDialog(
                title="First, select the percent of flavor.",
                content=ft.Text(
                    "The percent of flavor between 1 <> 100",
                    color="#D81F1F",
                    weight=ft.FontWeight.BOLD,
                ),
                actions=[ft.TextButton("OK", on_click=close_modal)],
                actions_alignment=ft.MainAxisAlignment.END,
            )
        )

    def valid_result(self) -> ft.FilledButton:
        """Valid for show result"""

        def valid_button(e: ft.Event[ft.Button]) -> None:

            def value_disabled() -> None:
                """Disabled text fields percent and button valid"""
                e.control.bgcolor = "#443B43"
                e.control.disabled = True
                self.field_percent.disabled = True

            if not self.field_percent.value or Dec(self.field_percent.value) > 100:
                self.modal_error()

            if self.field_quantity.value:
                percent = Dec(self.field_percent.value).quantize(Dec("0"))
                quantity = Dec(self.field_quantity.value)
                flavor = quantity * percent / 100
                base: Dec = quantity - flavor
                self.field_base.value = str(base)
                self.field_flavor.value = str(flavor)
                self.field_quantity.disabled = True
                value_disabled()

            elif self.field_base.value:
                percent = Dec(self.field_percent.value)
                base = Dec(self.field_base.value)
                flavor: Dec = base * percent / 100
                quantity: Dec = base + flavor
                self.field_quantity.value = str(quantity)
                self.field_flavor.value = str(flavor)
                self.field_base.disabled = True
                value_disabled()

            elif self.field_flavor.value:
                percent: Dec = Dec(self.field_percent.value) / 100
                flavor = Dec(self.field_flavor.value).quantize(Dec("0"))
                quantity = flavor / percent
                base = quantity - flavor
                self.field_quantity.value = str(quantity.quantize(Dec("0")))
                self.field_base.value = str(base.quantize(Dec("0")))
                self.field_flavor.disabled = True
                value_disabled()

        return ft.FilledButton(
            width=110,
            content="Valid",
            color="#FFFFFF",
            bgcolor="#2E8817",
            icon=ft.Icons.CHECK,
            style=ft.ButtonStyle(
                text_style=ft.TextStyle(weight=ft.FontWeight.BOLD),
                shape=ft.RoundedRectangleBorder(radius=7),
                icon_size=20,
                side=ft.BorderSide(color="#FFFFFF"),
            ),
            on_click=valid_button,
        )

    def reset_all(
        self,
    ) -> ft.FilledButton:
        """Button to reset all text fields"""

        def reset_all_button() -> None:
            for text_field in [
                self.field_quantity,
                self.field_base,
                self.field_flavor,
            ]:
                text_field.disabled = True
                text_field.value = ""

            self.field_percent.value = ""
            self.field_percent.disabled = False
            self.valid_button.bgcolor = "#2E8817"
            self.valid_button.disabled = False

        return ft.FilledButton(
            width=110,
            content="Reset",
            icon=ft.Icons.AUTORENEW,
            color="#FFFFFF",
            bgcolor="#DE1010",
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=7),
                icon_size=20,
                text_style=ft.TextStyle(weight=ft.FontWeight.BOLD),
                side=ft.BorderSide(color="#FFFFFF"),
            ),
            on_click=reset_all_button,
        )
