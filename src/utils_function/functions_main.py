import flet as ft


def title_app() -> ft.Container:

    return ft.Container(
        content=ft.Text(
            value="Diy Conversion",
            font_family="EmilysCandy",
            size=30,
            color="white",
            weight=ft.FontWeight.BOLD,
        ),
        bgcolor="#5C2E54",
        padding=ft.Padding.only(top=5, bottom=5, left=25, right=25),
        border_radius=20,
        margin=ft.Margin.only(bottom=25, top=125),
    )


def composition(main_page: ft.Page) -> ft.Container:

    def text_category(title: str) -> ft.Text:
        return ft.Text(
            value=title,
            weight=ft.FontWeight.BOLD,
            color="white",
        )

    def textfield_category(label: str, on_click=None) -> ft.TextField:
        return ft.TextField(
            width=175,
            label=label,
            color="#FFFFFF",
            bgcolor="#8E4983",
            border=ft.OutlineInputBorder(
                border_radius=15,
                side=ft.BorderSide(width=2, color=ft.Colors.BLACK),
            ),
            cursor_color="#FFFFFF",
            label_style=ft.TextStyle(color="#FFFFFF"),
            keyboard_type=ft.KeyboardType.NUMBER,
            input_filter=ft.NumbersOnlyInputFilter(),
            on_click=on_click,
        )

    def slider_change(e: ft.Event) -> None:
        result_percent.value = round(e.control.value)
        main_page.update()

    def slider_percent_flavor() -> ft.Slider:
        return ft.Slider(
            width=250,
            min=5,
            max=20,
            round=0,
            divisions=15,
            label="{value}%",
            on_change=slider_change,
        )

    def field_quantity(e: ft.Event) -> None:

        text_field_base.disabled = True
        text_field_flavor.disabled = True

    def reset_all_button(e: ft.Event) -> None:
        text_field_quantity.value = ""
        text_field_quantity.disabled = False
        text_field_base.value = ""
        text_field_base.disabled = False
        text_field_flavor.value = ""
        text_field_flavor.disabled = False
        text_result_quantity.value = "0"
        text_result_base.value = "0"
        text_result_flavor.value = "0"

        main_page.update()

    def valid_button(e: ft.Event) -> None:

        if text_field_base.disabled and text_field_flavor.disabled:
            result_quantity: int = int(text_field_quantity.value)
            result_base: int = int(text_field_quantity.value) - int(
                result_percent.value
            )

            print(result_quantity)
            print(result_base)
            text_result_quantity.value = str(result_quantity)
            text_result_base.value = str(result_base)
            text_result_flavor.value = str(
                result_quantity * int(result_percent.value) / 100
            )

    # Begin composition

    title_percent: ft.Text = text_category("Select Percent Flavor")
    slider_flavor: ft.Slider = slider_percent_flavor()
    result_percent: ft.Text = ft.Text(
        value="0", color="#FFFFFF", weight=ft.FontWeight.BOLD
    )
    text_result_quantity: ft.Text = ft.Text(
        value="0", color="#FFFFFF", weight=ft.FontWeight.BOLD
    )
    text_result_base: ft.Text = ft.Text(
        value="0", color="#FFFFFF", weight=ft.FontWeight.BOLD
    )
    text_result_flavor: ft.Text = ft.Text(
        value="0", color="#FFFFFF", weight=ft.FontWeight.BOLD
    )

    text_field_quantity: ft.TextField = textfield_category("Qty total", field_quantity)
    text_field_base: ft.TextField = textfield_category("Qty base")
    text_field_flavor: ft.TextField = textfield_category("Qty flavor")

    button_valid = ft.FilledButton(
        width=110,
        content="Valid",
        color="#FFFFFF",
        bgcolor="#388E35",
        icon=ft.Icons.CHECK,
        style=ft.ButtonStyle(
            text_style=ft.TextStyle(weight=ft.FontWeight.BOLD),
            shape=ft.RoundedRectangleBorder(radius=7),
            icon_size=20,
            padding=10,
            side=ft.BorderSide(color="#FFFFFF"),
        ),
        on_click=valid_button,
    )
    button_reset = ft.FilledButton(
        width=110,
        content="Reset All",
        icon=ft.Icons.AUTORENEW,
        color="#FFFFFF",
        bgcolor="#E21212",
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=7),
            padding=10,
            icon_size=20,
            text_style=ft.TextStyle(weight=ft.FontWeight.BOLD),
            side=ft.BorderSide(color="#FFFFFF"),
        ),
        on_click=reset_all_button,
    )

    return ft.Container(
        content=ft.Column(
            controls=[
                title_percent,
                slider_flavor,
                text_field_quantity,
                text_field_base,
                text_field_flavor,
                ft.Row(
                    controls=[
                        ft.Text(
                            value="Quantity",
                            color="#FFFFFF",
                            weight=ft.FontWeight.BOLD,
                        ),
                        text_result_quantity,
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                ft.Row(
                    controls=[
                        ft.Text(
                            value="Base",
                            color="#FFFFFF",
                            weight=ft.FontWeight.BOLD,
                        ),
                        text_result_base,
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                ft.Row(
                    controls=[
                        ft.Text(
                            value="Flavor",
                            color="#FFFFFF",
                            weight=ft.FontWeight.BOLD,
                        ),
                        text_result_flavor,
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                ft.Row(
                    controls=[
                        button_valid,
                        button_reset,
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )
