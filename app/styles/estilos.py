import flet as ft

class Colors:
    BG="#EDEAEA"
    CARD="#26378E"
    BORDER="#26378E"
    TEXT="#575758"
    PRIMARY="#334ACA"
    SUCCESS="#047B08"
    INFO="#04B4FA"
    DANGER="#FA0505"
    WHITE="#FFFFFF"
    BLACK="#000000"

class textos:
    H1=ft.TextStyle(size=26, height=1.2, weight=1.2, weight=ft.FontWeight.W_300, font_family="sans_serif", color="")
    H2=ft.TextStyle(size=20, height=1.2, weight=1.2, weight=ft.FontWeight.W_300, font_family="sans_serif", color="")
    H3=ft.TextStyle(size=14, height=1.2, weight=1.2, weight=ft.FontWeight.W_300, font_family="sans_serif", color="")
    Textos=ft.TextStyle(size=12, height=1.2, weight=1.2, weight=ft.FontWeight.W_300, font_family="sans_serif", color="")

class Inputs:
    INPUT_PRIMARY={
        "border_color":Colors.Border,
        "focused_border_color":Colors.PRIMARY,
        "cursor_color":Colors.PRIMARY,
        "width":500,
        "text_style":textos.text,
        "label_style":textos.text,
        "bgcolor":Colors.BG
    }

class Buttons:
    BUTTON_PRIMARY=ft.ButtonStyle(bgcolor=Colors.PRIMARY, color=Colors.WHITE, padding=10, shape=ft.RoundedRectangleBorder(radius=8))
    BUTTON_SUCCESS=ft.ButtonStyle(bgcolor=Colors.SUCCESS, color=Colors.WHITE, padding=10, shape=ft.RoundedRectangleBorder(radius=8))
    BUTTON_DANGER=ft.ButtonStyle(bgcolor=Colors.DANGER, color=Colors.WHITE, padding=10, shape=ft.RoundedRectangleBorder(radius=8))

class Card:
    tarjeta={
        "width":600,
        "padding":16,
        "border_radius":12,
        "bgcolor":Colors.BG,
        "border":ft.BORDER.all(2, Colors.BORDER)

    }