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
                                    ft.Button(content="ALPHA",icon=ft.Image(src="1.png",width=96,height=96,),),
                                    ft.Button(content="BRAVO",icon=ft.Image(src="2.png",width=96,height=96,),),
                                    ft.Button(content="CHARLIE",icon=ft.Image(src="016.png",width=96,height=96,),),
                                    ft.Button(content="DELTA",icon=ft.Image(src="030.png",width=96,height=96,),),
                                ],

                                alignment=ft.MainAxisAlignment.SPACE_AROUND,
                            ),

                            # Deuxième rangée
                            ft.Row(
                                controls=[
                                    ft.Button(content="ECHO",icon=ft.Image(src="087.png",width=96,height=96,),),
                                    ft.Button(content="FOXTROT",icon=ft.Image(src="088.png",width=96,height=96,),),
                                    ft.Button(content="GOLF",icon=ft.Image(src="090.png",width=96,height=96,),),
                                    ft.Button(content="INDIA",icon=ft.Image(src="100.png",width=96,height=96,),),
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

                    width= 1250,
                    height= 300,

                    content=ft.Row(
                        controls=[
                            ft.Button(content="🌐",icon=ft.Image(src="209.png",width=96,height=96,),),
                            ft.Button(content="✉",icon=ft.Image(src="234.png",width=96,height=96,),),
                            ft.Button(content="🎵",icon=ft.Image(src="391.png",width=96,height=96,),),
                            ft.Button(content="⚙",icon=ft.Image(src="397.png",width=96,height=96,),),
                            ft.Button(content="⚙",icon=ft.Image(src="505.png",width=96,height=96,),),
                        ],

                        alignment=ft.MainAxisAlignment.SPACE_AROUND,
                    ),

                    left=15,
                    bottom=20,
                ),
            ],
        )
    )


ft.run(main,assets_dir="./icone")
