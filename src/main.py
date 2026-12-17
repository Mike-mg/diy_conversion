"""
Enter in program
"""

import flet as ft

from src.utils_function.functions_main import Composition


def main(page: ft.Page) -> None:
    """
    Main page of program
    """
    page.title = "Diy Conversion"
    page.padding = 0
    page.fonts = {
        "EmilysCandy": "fonts/EmilysCandy-Regular.ttf",
    }

    page.bgcolor = ft.Colors.TRANSPARENT
    page.decoration = ft.BoxDecoration(
        image=ft.DecorationImage(
            src="images/diy_conversion_background.png", fit=ft.BoxFit.COVER
        )
    )

    composition_container = Composition(page)

    page.add(
        ft.Container(
            content=ft.Column(
                controls=[
                    composition_container.title,
                    composition_container.field_percent,
                    composition_container.field_quantity,
                    composition_container.field_base,
                    composition_container.field_flavor,
                    ft.Row(
                        controls=[
                            composition_container.valid_button,
                            composition_container.reset_all(),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            align=ft.Alignment.CENTER,
        )
    )


if __name__ == "__main__":
    ft.run(main, assets_dir="assets")
