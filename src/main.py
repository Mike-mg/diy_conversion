import flet as ft

from utils_function.functions_main import composition, title_app


def main(page: ft.Page) -> None:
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

    page.add(
        ft.Container(
            content=ft.Column(
                controls=[title_app(), composition(page)],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            align=ft.Alignment.CENTER,
        )
    )


if __name__ == "__main__":
    ft.run(main, assets_dir="assets")
