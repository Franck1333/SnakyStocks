import flet as ft

#Aide fournie par iA GEMINI

def main(page: ft.Page):
  
  bouton_alpha = ft.Button(
      content="ALPHA",
      # On passe un contrôle Image au paramètre icon :
      icon=ft.Image(
          src="2.png",  # Nom du fichier dans le dossier courant
          width=64,  # Dimension pour une l'icône
          height=64, # Dimension pour une l'icône
      ),
  )

  bouton_bravo = ft.Button(content="BRAVO",icon=ft.Image(src="2.png",width=128,height=128,),)  
  bouton_charlie = ft.Button(content="CHARLIE",icon=ft.Image(src="2.png",width=256,height=256,),)

  page.add(bouton_alpha)
  page.add(bouton_bravo)
  page.add(bouton_charlie)

# assets_dir="." indique à Flet de chercher les fichiers locaux dans le dossier courant
ft.run(main, assets_dir=".")
