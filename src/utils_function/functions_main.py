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

    def ft_text(value: str = "0") -> ft.Text:
        return ft.Text(value=value, color="#FFFFFF", weight=ft.FontWeight.BOLD)

    def textfield_category(label: str, value: str = "0", on_click=None) -> ft.TextField:
        return ft.TextField(
            width=175,
            label=label,
            value=value,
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
            on_change=on_click,
        )

    def fermer(e: ft.Event[ft.TextButton]):
        main_page.pop_dialog()

    def reset_all_button(e: ft.Event) -> None:
        text_field_quantity.disabled = False
        text_field_base.disabled = False
        text_field_flavor.disabled = False
        text_field_percent.disabled = False

        text_field_percent.value = ""
        text_field_quantity.value = ""
        text_field_base.value = ""
        text_field_flavor.value = ""

        text_result_percent.value = "0"
        text_result_quantity.value = "0"
        text_result_base.value = "0"
        text_result_flavor.value = "0"
        main_page.update()

    def valid_button(e: ft.Event) -> None:
        result_percent = int(text_field_percent.value)

        if result_percent <= 0:
            main_page.show_dialog(
                ft.AlertDialog(
                    modal=True,
                    title=ft.Text("Check percent flavor ..", color="#D81F1F"),
                    content=ft.Text("Select percent."),
                    actions=[ft.TextButton("OK", on_click=fermer)],
                    actions_alignment=ft.MainAxisAlignment.END,
                )
            )

    # Begin composition

    text_result_percent: ft.Text = ft_text()
    text_result_quantity: ft.Text = ft_text()
    text_result_base: ft.Text = ft_text()
    text_result_flavor: ft.Text = ft_text()

    def field_percent(e: ft.Event) -> None:
        result_percent: int = int(e.control.value)
        print(result_percent)
        print(type(result_percent))
        text_result_percent.value = str(result_percent)

    text_field_percent: ft.TextField = textfield_category("Percent")

    def field_quantity(e: ft.Event) -> None:
        pass

    text_field_quantity: ft.TextField = textfield_category("Total")

    def field_base(e: ft.Event) -> None:
        pass

    text_field_base: ft.TextField = textfield_category("Base")

    def field_flavor(e: ft.Event) -> None:
        pass

    text_field_flavor: ft.TextField = textfield_category("Flavor")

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
                text_field_percent,
                text_field_quantity,
                text_field_base,
                text_field_flavor,
                ft.Column(
                    controls=[
                        ft.Row(
                            controls=[
                                ft_text("Percent"),
                                text_result_percent,
                            ],
                            alignment=ft.MainAxisAlignment.CENTER,
                        ),
                        ft.Row(
                            controls=[
                                ft_text("Quantity"),
                                text_result_quantity,
                            ],
                            alignment=ft.MainAxisAlignment.CENTER,
                        ),
                        ft.Row(
                            controls=[
                                ft_text("Base"),
                                text_result_base,
                            ],
                            alignment=ft.MainAxisAlignment.CENTER,
                        ),
                        ft.Row(
                            controls=[
                                ft_text("Flavor"),
                                text_result_flavor,
                            ],
                            alignment=ft.MainAxisAlignment.CENTER,
                        ),
                    ],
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
