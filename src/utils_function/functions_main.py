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
        margin=ft.Margin.only(bottom=25, top=50),
    )


def composition(main_page: ft.Page) -> ft.Container:

    def text_category(title: str) -> ft.Text:
        return ft.Text(
            value=title,
            weight=ft.FontWeight.BOLD,
            color="white",
        )

    def textfield_category(label: str) -> ft.TextField:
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
        )

    def result(label: str, resultat: int = 0) -> ft.Row:
        return ft.Row(
            controls=[
                ft.Text(value=label, color="#FFFFFF", weight=ft.FontWeight.BOLD),
                ft.Text(
                    value=str(resultat), color="#FFFFFF", weight=ft.FontWeight.BOLD
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
        )

    def slider_percent_flavor() -> ft.Slider:
        return ft.Slider(
            width=250,
            min=5,
            max=20,
            round=0,
            divisions=15,
            label="{value}",
        )

    # Begin composition

    title_percent: ft.Text = text_category("Select Percent Flavor")
    slider_flavor: ft.Slider = slider_percent_flavor()
    result_quantity: ft.Row = result("Quantity :")
    result_base: ft.Row = result("Base :")
    result_flavor: ft.Row = result("Flavor :")

    # r1 = result("Quantity")
    # def slider_change(e: ft.Event) -> None:
    #     result_percent.value = round(e.control.value)
    # Textfield elements
    text_field_quantity: ft.TextField = textfield_category("Qty total")
    text_field_base: ft.TextField = textfield_category("Qty base")
    text_field_flavor: ft.TextField = textfield_category("Qty flavor")

    def reset_all_button(e: ft.Event) -> None:
        text_field_quantity.value = ""
        text_field_base.value = ""
        text_field_flavor.value = ""
        main_page.update()

    def valid_button(e: ft.Event) -> None:
        result_quantity = int(text_field_quantity.value or int("0"))
        result_base = int(text_field_base.value or int("0"))
        result_flavor = int(text_field_flavor.value or int("0"))

        print(result_quantity)
        print(result_base)
        print(result_flavor)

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
                result_quantity,
                result_base,
                result_flavor,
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
