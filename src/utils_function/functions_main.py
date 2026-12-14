import decimal

import flet as ft


def title_app() -> ft.Container:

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


def textfield_category(label: str, value: str, on_click_field=None) -> ft.TextField:

    return ft.TextField(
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
    )


def on_click_field_percent(e: ft.Event) -> None:
    field_quantity.value = ""
    field_base.value = ""
    field_flavor.value = ""
    field_quantity.disabled = False
    field_base.disabled = False
    field_flavor.disabled = False


def on_click_field_quantity(e: ft.Event) -> None:
    field_base.disabled = True
    field_flavor.disabled = True


def on_click_field_base(e: ft.Event) -> None:
    field_quantity.disabled = True
    field_flavor.disabled = True


def on_click_field_flavor(e: ft.Event) -> None:
    field_quantity.disabled = True
    field_base.disabled = True


def modal_error(main_page: ft.Page) -> None:

    def close_modal(e: ft.Event) -> None:
        main_page.pop_dialog()

    main_page.show_dialog(
        ft.AlertDialog(
            modal=True,
            # title=ft.Text("Check percent flavor ..", color="#D81F1F"),
            content=ft.Text(
                "Select first percent flavor.",
                color="#D81F1F",
                weight=ft.FontWeight.BOLD,
            ),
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

        if not field_percent.value or decimal.Decimal(field_percent.value) > 100:
            modal_error(main_page)

        if field_quantity.value:
            percent = decimal.Decimal(field_percent.value)
            quantity = decimal.Decimal(field_quantity.value)
            flavor = quantity * percent / 100
            base: decimal.Decimal = quantity - flavor
            field_base.value = str(base)
            field_flavor.value = str(flavor)

        elif field_base.value:
            percent = decimal.Decimal(field_percent.value)
            base = decimal.Decimal(field_base.value)
            flavor: decimal.Decimal = base * percent / 100
            quantity: decimal.Decimal = base + flavor
            field_quantity.value = str(quantity)
            field_flavor.value = str(flavor)

        elif field_flavor.value:
            percent: decimal.Decimal = decimal.Decimal(field_percent.value) / 100
            flavor = decimal.Decimal(field_flavor.value)
            quantity = flavor / percent
            base = quantity - flavor
            field_quantity.value = str(
                decimal.Decimal(quantity).quantize(decimal.Decimal("0"))
            )
            field_base.value = str(base)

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


field_percent: ft.TextField = textfield_category("Percent", "", on_click_field_percent)
field_quantity: ft.TextField = textfield_category("Total", "", on_click_field_quantity)
field_base: ft.TextField = textfield_category("Base", "", on_click_field_base)
field_flavor: ft.TextField = textfield_category("Flavor", "", on_click_field_flavor)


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
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )
