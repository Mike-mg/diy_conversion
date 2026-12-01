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

    def slider_change(e) -> None:
        result_percent.value = round(e.control.value)

    slider_flavor_percent = ft.Slider(
        width=250, min=5, max=20, divisions=15, label="{value}", on_change=slider_change
    )

    # Element Percent flavor
    title_percent = ft.Text(
        value="Select Percent Flavor",
        weight=ft.FontWeight.BOLD,
        color="white",
    )

    title_total = ft.Text(
        value="Select Total Qauntity",
        weight=ft.FontWeight.BOLD,
        color="white",
    )

    title_base = ft.Text(
        value="Select Total Base",
        weight=ft.FontWeight.BOLD,
        color="white",
    )

    title_flavor = ft.Text(
        value="Select Total Flavor",
        weight=ft.FontWeight.BOLD,
        color="white",
    )

    result_percent = ft.Text(value="0", color="white")
    result_total = ft.Text(value="0", color="white")
    result_base = ft.Text(value="0", color="white")
    result_flavor = ft.Text(value="0", color="white")

    def function_quantity(e) -> None:
        text_field_base.disabled = True
        text_field_flavor.disabled = True
        result_total.value = e.control.value
        print(type(result_percent))
        print(type(e.control.value))
        # result_base.value =
        # result_flavor.value =
        main_page.update()

    text_field_quantity = ft.TextField(
        width=175,
        label="Qty total",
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

    text_field_base = ft.TextField(
        width=175,
        label="Qty base",
        color="#FFFFFF",
        bgcolor="#8E4983",
        border_radius=10,
        border_width=2,
        border_color="#FFFFFF",
        cursor_color="#FFFFFF",
        label_style=ft.TextStyle(color="#FFFFFF"),
        disabled=False,
        keyboard_type=ft.KeyboardType.NUMBER,
        input_filter=ft.NumbersOnlyInputFilter(),
    )

    text_field_flavor = ft.TextField(
        width=175,
        label="Qty flavor",
        color="#FFFFFF",
        bgcolor="#8E4983",
        border_radius=10,
        border_width=2,
        border_color="#FFFFFF",
        cursor_color="#FFFFFF",
        label_style=ft.TextStyle(color="#FFFFFF"),
        disabled=False,
        keyboard_type=ft.KeyboardType.NUMBER,
        input_filter=ft.NumbersOnlyInputFilter(),
    )

    def reset_all(e):
        text_field_base.disabled = False
        text_field_flavor.disabled = False
        main_page.update()

    button_reset = ft.Button(
        content="Reset All",
        icon=ft.Icons.CHECK,
        color=ft.Colors.WHITE,
        bgcolor=ft.Colors.BLUE,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=15),
            padding=20,
        ),
        on_click=reset_all,
    )

    return ft.Container(
        content=ft.Column(
            controls=[
                slider_flavor_percent,
                title_percent,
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
                button_reset,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )
