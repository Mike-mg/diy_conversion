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
        border=ft.Border.all(2, "white"),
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
            border_radius=10,
            border=ft.OutlineInputBorder(
                border_radius=15,
                side=ft.BorderSide(width=2, color=ft.Colors.BLACK),
            ),
            border_color="#FFFFFF",
            cursor_color="#FFFFFF",
            label_style=ft.TextStyle(color="#FFFFFF"),
            disabled=False,
            keyboard_type=ft.KeyboardType.NUMBER,
            input_filter=ft.NumbersOnlyInputFilter(),
            on_submit=function_quantity,
        )

    def slider_change(e: ft.Event) -> None:
        result_percent.value = round(e.control.value)

    def function_quantity(e: ft.Event) -> None:
        text_field_base.disabled = True
        text_field_flavor.disabled = True
        result_total.value = e.control.value
        main_page.update()

    slider_flavor_percent = ft.Slider(
        width=250, min=5, max=20, divisions=15, label="{value}", on_change=slider_change
    )
    # Title elements
    title_percent: ft.Text = text_category("Select Percent Flavor")
    title_total: ft.Text = text_category("Select Total Qauntity")
    title_base: ft.Text = text_category("Select Total Base")
    title_flavor: ft.Text = text_category("Select Total Flavor")

    # Result elements
    result_percent = ft.Text(value="0", color="white")
    result_total = ft.Text(value="0", color="white")
    result_base = ft.Text(value="0", color="white")
    result_flavor = ft.Text(value="0", color="white")

    # Textfield elements
    text_field_quantity: ft.TextField = textfield_category("Qty total")
    text_field_base: ft.TextField = textfield_category("Qty base")
    text_field_flavor: ft.TextField = textfield_category("Qty flavor")

    def reset_all(e: ft.Event) -> None:
        text_field_quantity.disabled = False
        text_field_base.disabled = False
        text_field_flavor.disabled = False
        main_page.update()

    button_valid = ft.Button(
        content="Valid",
        color="#FFFFFF",
        bgcolor="#388E35",
        icon=ft.Icons.CHECK_CIRCLE_OUTLINE,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=15),
            icon_size=30,
            padding=15,
            side=ft.BorderSide(color="#FFFFFF"),
        ),
    )
    button_reset = ft.Button(
        content="Reset All",
        icon=ft.Icons.AUTORENEW,
        color="#FFFFFF",
        bgcolor="#E21212",
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=15),
            padding=15,
            icon_size=30,
            text_style=ft.TextStyle(weight=ft.FontWeight.BOLD),
            side=ft.BorderSide(color="#FFFFFF"),
        ),
        on_click=reset_all,
    )

    return ft.Container(
        content=ft.Column(
            controls=[
                title_percent,
                slider_flavor_percent,
                result_percent,
                title_total,
                text_field_quantity,
                result_total,
                title_base,
                text_field_base,
                result_base,
                title_flavor,
                text_field_flavor,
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
