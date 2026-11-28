import flet as ft


def arome_pourcentage(main_page: ft.Page) -> ft.Container:
    label_pourcentage = ft.Text(
        value="Valeur : 5", weight=ft.FontWeight.BOLD, color="white"
    )

    def change_pourcentage(e: ft.Event[ft.Slider]) -> None:
        label_pourcentage.value = f"Valeur : {round(e.control.value or 0)}"
        main_page.update()

    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    value="Select Pourcent Flavor",
                    weight=ft.FontWeight.BOLD,
                    color="white",
                ),
                ft.Slider(
                    value=5,
                    min=5,
                    max=20,
                    divisions=15,
                    label="{value}",
                    on_change=change_pourcentage,
                ),
                label_pourcentage,
            ],
            spacing=0,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        bgcolor="#561c43",
        width=300,
        border=ft.Border.all(2, "white"),
        padding=10,
        border_radius=10,
    )


def select_quantity(main_page: ft.Page, title: str) -> tuple[ft.Container, ft.Text]:

    def text_input(e) -> None:
        result_text.value = e.control.value
        print(type(result_text.value))
        main_page.update()

    result_text = ft.Text(
        value=f"{0}",
        weight=ft.FontWeight.BOLD,
        color="white",
    )

    cont = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    value=title,
                    weight=ft.FontWeight.BOLD,
                    color="white",
                ),
                ft.TextField(
                    width=175,
                    label=title,
                    color="white",
                    keyboard_type=ft.KeyboardType.NUMBER,
                    input_filter=ft.NumbersOnlyInputFilter(),
                    on_change=text_input,
                ),
                result_text,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        bgcolor="#561c43",
        width=300,
        # height=100,
        border=ft.Border.all(2, "white"),
        padding=10,
        border_radius=10,
    )
    main_page.update()

    return (cont, result_text)
