import flet as ft
import flet_video as ftv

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

                ft.Container(
                # ==================================================
                # BACKGROUND image
                # Positionnée dans le Stack
                # mais organisée avec un Row
                # ==================================================

                   content=ft.Row(
                       controls=[
                           ft.Image(src="0000.jpg",width=1920,height=1080,fit=ft.BoxFit.FILL,anti_alias=True,filter_quality=ft.FilterQuality.HIGH,),
                       ],
                   ),
                ),

                # ft.Container(
                # # ==================================================
                # # BACKGROUND video
                # # Positionnée dans le Stack
                # # mais organisée avec un Row
                # # ==================================================
                #
                #     content=ft.Row(
                #         controls=[
                #                 ft.SafeArea(
                #                     expand=True,
                #                     content=ftv.Video(
                #                         expand=True, #Active l'expansion de la vidéo pour remplir l'espace disponible
                #                         muted=True, #Active le mode muet pour la vidéo
                #                         autoplay=True, #Active la lecture automatique
                #                         controls=None, #Désactive les contrôles de lecture
                #                         filter_quality=ft.FilterQuality.HIGH, #Active la qualité de filtrage pour la vidéo
                #                         playlist_mode=ftv.PlaylistMode.LOOP, #Active le mode de lecture en boucle pour la playlist
                #
                #                         playlist=[
                #                             ftv.VideoMedia("bf.mp4"),],),)
                #         ],
                #     ),
                # ),

                ft.Container(
                # ==================================================
                # STATUS BAR
                # Positionnée dans le Stack
                # mais organisée avec un Row
                # ==================================================

                    content=ft.Row(
                        controls=[
                            ft.Text("09:41"),
                            ft.Text("WiFi"),
                            ft.Text("🔋100%"),
                        ],

                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),

                    left=20,
                    right=20,
                    top=10,
                ),


                ft.Container(
                # ==================================================
                # APPLICATIONS
                # Positionnées dans le Stack
                # organisées avec Column + Row
                # ==================================================

                    content=ft.Column(
                        controls=[                            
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


                ft.Container(
                # ==================================================
                # DOCK
                # Positionné avec Stack
                # organisé avec Row
                # ==================================================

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

#####
ft.run(main,assets_dir="./icone")
