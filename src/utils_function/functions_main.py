import decimal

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


def textfield_category(label: str, value: str, on_click_field=None) -> ft.TextField:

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
        on_click=on_click_field,
    )


def on_click_field_quantity(e: ft.Event) -> None:
    field_base.disabled = True
    field_flavor.disabled = True


def on_click_field_base(e: ft.Event) -> None:
    field_quantity.disabled = True
    field_flavor.disabled = True


def on_click_field_flavor(e: ft.Event) -> None:
    field_quantity.disabled = True
    field_base.disabled = True


field_percent: ft.TextField = textfield_category("Percent", "")
field_quantity: ft.TextField = textfield_category("Total", "", on_click_field_quantity)
field_base: ft.TextField = textfield_category("Base", "", on_click_field_base)
field_flavor: ft.TextField = textfield_category("Flavor", "", on_click_field_flavor)


def modal_error(main_page: ft.Page) -> None:

    def close_modal(e: ft.Event) -> None:
        main_page.pop_dialog()

    main_page.show_dialog(
        ft.AlertDialog(
            modal=True,
            title=ft.Text("Check percent flavor ..", color="#D81F1F"),
            content=ft.Text("Select percent.", color="#D81F1F"),
            actions=[ft.TextButton("OK", on_click=close_modal)],
            actions_alignment=ft.MainAxisAlignment.END,
        )
    )


def button_valid(
    main_page: ft.Page,
    field_percent: ft.TextField,
    field_quantity: ft.TextField,
    field_base: ft.TextField,
    field_flavor: ft.TextField,
) -> ft.FilledButton:

    def valid_button(e: ft.Event) -> None:

        # field_percent.value = "0"
        # field_quantity.value = "0"
        # field_base.value = "0"
        # field_flavor.value = "0"

        if not field_percent.value:
            modal_error(main_page)


        # if int(field_quantity.value) > 0:
        #     field_base.disabled = True
        #     field_flavor.disabled = True
        #     field_flavor.value = str(
        #         decimal.Decimal(field_quantity.value)
        #         * decimal.Decimal(field_percent.value)
        #         / 100
        #     )
        #     field_base.value = str(int(field_quantity.value) - int(field_flavor.value))

    return ft.FilledButton(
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


def button_reset(
    main_page: ft.Page,
    text_field_percent: ft.TextField,
    text_field_quantity: ft.TextField,
    text_field_base: ft.TextField,
    text_field_flavor: ft.TextField,
) -> ft.FilledButton:

    def reset_all_button(e: ft.Event) -> None:
        text_field_percent.disabled = False
        text_field_percent.value = ""
        text_field_quantity.disabled = False
        text_field_quantity.value = ""
        text_field_base.disabled = False
        text_field_base.value = ""
        text_field_flavor.disabled = False
        text_field_flavor.value = ""

        main_page.update()

    return ft.FilledButton(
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


def composition(main_page: ft.Page) -> ft.Container:

    return ft.Container(
        content=ft.Column(
            controls=[
                field_percent,
                field_quantity,
                field_base,
                field_flavor,
                ft.Row(
                    controls=[
                        button_valid(
                            main_page,
                            field_percent,
                            field_quantity,
                            field_base,
                            field_flavor,
                        ),
                        button_reset(
                            main_page,
                            field_percent,
                            field_quantity,
                            field_base,
                            field_flavor,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    margin=ft.Margin.only(top=25),
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )
