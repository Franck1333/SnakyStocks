import flet as ft


def app_button(name):
    return ft.Container(
        width=64,
        height=64,
        content=ft.CupertinoButton(
            content=name
        ),
    )


def main(page: ft.Page):

    page.title = "Homescreen Complexifié"
    page.padding = 0

    # ==================================================
    # CANEVAS PRINCIPAL
    # ==================================================

    page.add(

        ft.Stack(
            width=1280,
            height=720,

            controls=[

                # ==================================================
                # STATUS BAR
                # Positionnée dans le Stack
                # mais organisée avec un Row
                # ==================================================

                ft.Container(

                    content=ft.Row(
                        controls=[
                            ft.Text("09:41"),
                            ft.Text("WiFi"),
                            ft.Text("🔋 100%"),
                        ],

                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),

                    left=20,
                    right=20,
                    top=15,
                ),


                # ==================================================
                # APPLICATIONS
                # Positionnées dans le Stack
                # organisées avec Column + Row
                # ==================================================

                ft.Container(

                    content=ft.Column(
                        controls=[
                            #https://flet.dev/docs/controls/button#buttons-with-icons
                            #https://flet.dev/docs/controls/iconbutton
                            
                            # Première rangée
                            ft.Row(
                                controls=[
                                    ft.Button(content="ALPHA", icon=ft.Icons.WAVES_ROUNDED),
                                    ft.Button(content="BRAVO",icon=ft.Icons.PARK_ROUNDED,icon_color=ft.Colors.GREEN_400),
                                    app_button("CHARLIE01"),
                                    app_button("CHARLIE02"),
                                    app_button("DELTA"),
                                ],

                                alignment=ft.MainAxisAlignment.SPACE_AROUND,
                            ),

                            # Deuxième rangée
                            ft.Row(
                                controls=[
                                    app_button("ECHO"),
                                    app_button("FOXTROT"),
                                    app_button("GOLF"),
                                    app_button("INDIA"),
                                ],

                                alignment=ft.MainAxisAlignment.SPACE_AROUND,
                            ),
                        ],

                        spacing=19,
                    ),

                    left=15,
                    right=15,
                    top=120,
                ),


                # ==================================================
                # DOCK
                # Positionné avec Stack
                # organisé avec Row
                # ==================================================

                ft.Container(

                    width=1024,
                    height= 512,

                    content=ft.Row(
                        controls=[
                            app_button("🌐"),
                            app_button("✉"),
                            app_button("🎵"),
                            app_button("⚙"),
                        ],

                        alignment=ft.MainAxisAlignment.SPACE_AROUND,
                    ),

                    left=15,
                    bottom=20,
                ),
            ],
        )
    )


ft.run(main)
