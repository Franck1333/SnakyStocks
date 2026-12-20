#Aide GPT + Documentations
#Aide: https://flet.dev/docs/controls/responsiverow/?utm_source=chatgpt.com
#Aide: https://flet.dev/docs/types/window/

import flet as ft

def main(page: ft.Page):
    page.title = "Responsive Rows Example" # Définit le titre de la page
    page.padding = 0 #Suppresion du padding par défaut de la page
    page.spacing = 0 #Suppresion de l'espacement par défaut de la page
    page.window.width = 480     #Fixe la largeur de la fenêtre à 480 pixels (pour tester le comportement responsive)
    page.window.height = 800    #Fixe la hauteur de la fenêtre à 800 pixels (pour tester le comportement responsive)

    page.add(
        ft.Column(
                controls=[                                              #Ajoute un contrôle Column pour organiser les éléments verticalement
                    ft.ResponsiveRow(                                   #Crée un row responsive
                        controls=[                                      #Ajoute des boutons avec des icônes et des tailles d'icônes différentes

                            ft.Button(content="ALPHA",icon=ft.Image(src="2.png",width=96,height=96,),
                                col={                                   # Définition des colonnes pour différents types d'écrans (breakpoints)
                                    ft.ResponsiveRowBreakpoint.XS: 12,  # Pour les écrans très petits
                                    ft.ResponsiveRowBreakpoint.MD: 6,   # Pour les écrans moyens
                                    ft.ResponsiveRowBreakpoint.LG: 3,   # Pour les écrans larges
                                },),

                            ft.Button(content="BRAVO",icon=ft.Image(src="2.png",width=96,height=96,),
                                col={
                                    ft.ResponsiveRowBreakpoint.XS: 12,
                                    ft.ResponsiveRowBreakpoint.MD: 6,
                                    ft.ResponsiveRowBreakpoint.LG: 3,
                                },),

                            ft.Button(content="CHARLIE",icon=ft.Image(src="2.png",width=24,height=24,),
                                col={
                                    ft.ResponsiveRowBreakpoint.XS: 12,
                                    ft.ResponsiveRowBreakpoint.MD: 6,
                                    ft.ResponsiveRowBreakpoint.LG: 3,
                                },),

                            ft.Button(content="DELTA",icon=ft.Image(src="2.png",width=24,height=24,),
                                col={
                                    ft.ResponsiveRowBreakpoint.XS: 12,
                                    ft.ResponsiveRowBreakpoint.MD: 6,
                                    ft.ResponsiveRowBreakpoint.LG: 3,
                                },),

                            ft.Button(content="ECHO",icon=ft.Image(src="2.png",width=128,height=128,),
                                col={
                                    ft.ResponsiveRowBreakpoint.XS: 12,
                                    ft.ResponsiveRowBreakpoint.MD: 6,
                                    ft.ResponsiveRowBreakpoint.LG: 3,
                                },),

                            ft.Button(content="FOXTROT",icon=ft.Image(src="2.png",width=128,height=128,),
                                col={
                                    ft.ResponsiveRowBreakpoint.XS: 12,
                                    ft.ResponsiveRowBreakpoint.MD: 6,
                                    ft.ResponsiveRowBreakpoint.LG: 3,
                                },),

                            ft.Button(content="GOLF",icon=ft.Image(src="2.png",width=256,height=256,),
                                col={
                                    ft.ResponsiveRowBreakpoint.XS: 12,
                                    ft.ResponsiveRowBreakpoint.MD: 6,
                                    ft.ResponsiveRowBreakpoint.LG: 3,
                                },),                                                                                                                
                        ],
                    ),
                
                ]
            )
        )


if __name__ == "__main__":
    ft.run(main,assets_dir=".")
