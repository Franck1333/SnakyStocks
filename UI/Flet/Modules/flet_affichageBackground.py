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
            width=1920,
            height=1080,
            controls=[

                ft.Container(
                # ==================================================
                # BACKGROUND image
                # Positionnée dans le Stack
                # mais organisée avec un Row
                # ==================================================

                   content=ft.Row(
                       controls=[
                           ft.Image(src="0000.jpg",width=1920,height=1080,fit=ft.BoxFit.COVER,anti_alias=True,filter_quality=ft.FilterQuality.HIGH,),
                       ],
                   ),
                ),

                # ft.Container(
                # # ==================================================
                # # BACKGROUND video
                # # Positionnée dans le Stack
                # # mais organisée avec un Row
                # # ==================================================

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

                #                         playlist=[
                #                             ftv.VideoMedia("bf3.mp4"),],),)
                #         ],
                #     ),
                # ),

        )
    )

#####
ft.run(main,assets_dir=".")
