#Aide: https://flet.dev/docs/controls/video#platform-support
import flet as ft
import flet_video as ftv


def main(page: ft.Page):
    page.add(
        ft.SafeArea(
            expand=True,
            content=ftv.Video(
                expand=True, #Active l'expansion de la vidéo pour remplir l'espace disponible
                autoplay=True, #Active la lecture automatique
                controls=None, #Désactive les contrôles de lecture
                playlist_mode=ftv.PlaylistMode.LOOP, #Active le mode de lecture en boucle pour la playlist

                playlist=[
                    ftv.VideoMedia(
                        "https://user-images.githubusercontent.com/28951144/229373720-14d69157-1a56-4a78-a2f4-d7a134d7c3e9.mp4"
                    ),
                ],
            ),
        )
    )


if __name__ == "__main__":
    ft.run(main)
