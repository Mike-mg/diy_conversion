from pathlib import Path

import flet as ft

from utils_function.functions_main import arome_pourcentage, select_quantity


def main(page: ft.Page) -> None:
    page.title = "Diy Conversion"
    # page.window.width = 390
    # page.window.height = 844
    # page.window.resizable = False  # optionnel, garde le format fixe
    page.padding = 25
    page.bgcolor = ft.Colors.TRANSPARENT
    page.decoration = ft.BoxDecoration(
        image=ft.DecorationImage(
            src=str(
                Path(__file__).parent
                / "assets"
                / "images"
                / "diy_conversion_background.png"
            ),
            fit=ft.BoxFit.FILL,
        ),
    )
    page.fonts = {
        "EmilysCandy": "fonts/EmilysCandy-Regular.ttf",
    }

    aroma_pourcentage: ft.Container = arome_pourcentage(page)

    select_quantity_base: tuple[ft.Container, ft.Text] = select_quantity(
        page, "Quantity Base"
    )
    select_quantity_flavor: tuple[ft.Container, ft.Text] = select_quantity(
        page, "Quantity Flavor"
    )
    select_quantity_total: tuple[ft.Container, ft.Text] = select_quantity(
        page, "Total Quantity"
    )

    page.add(
        ft.Column(
            controls=[
                ft.Container(
                    content=ft.Text(
                        value="Diy Conversion",
                        font_family="EmilysCandy",
                        size=30,
                        color="white",
                        weight=ft.FontWeight.BOLD,
                    ),
                    bgcolor="#2E0527",
                    padding=ft.Padding.only(top=5, bottom=5, left=25, right=25),
                    border_radius=20,
                    margin=ft.Margin.only(bottom=25),
                ),
                aroma_pourcentage,
                select_quantity_base[0],
                select_quantity_flavor[0],
                select_quantity_total[0],
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            align=ft.Alignment.CENTER,
            spacing=50,
        )
    )

    print(
        select_quantity_total[1].value * 2
        if int(select_quantity_total[1].value) >= 0
        else 0
    )


if __name__ == "__main__":
    ft.run(main)
