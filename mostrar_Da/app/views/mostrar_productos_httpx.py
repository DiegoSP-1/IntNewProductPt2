import flet as ft
from typing import Any
from app.services.transacciones_api_productos_httpx import list_products, get_product, create_product, update_product, delete_product
from app.components.popup import show_popup, show_popup_auto_close, show_snackbar, confirm_dialog
from app.components.error import ApiError, api_error_to_text
from app.styles.estilos import Colors, Textos, Cards
from app.views.nuevo_editar import formulario_nuevo_editar_producto #Se agrega la ventana de nuevo/editar

def products_view(page:ft.Page) -> ft.Control:
    ########### Nuevo producto ###########
    # Esta función se ejecuta al hacer click en "Nuevo producto"
    # lo que hace en primer lugar es abrir la ventana para captura de datos
    def inicio_nuevo_producto(_e):
        # Se crea la función para transferir al formulario de nuevo producto
        async def crear_nuevo_producto(data:dict): # Esta función se lleva a la ventana para capturar
            try:
                # Se conecta a transacciones_api_productos_httpx.py para crear en la BD un nuevo producto
                await create_product(data)
                await show_snackbar(page, "Éxito", "Producto creado.", bgcolor=Colors.SUCCESS)
                await actualizar_data()
            except ApiError as ex:
                await show_popup(page, "Error", api_error_to_text(ex))
            except Exception as ex:
                await show_snackbar(page, "Error", str(ex), bgcolor=Colors.DANGER)
        
        # Se llama a la función para abrir la ventana y poder capturar los datos,
        # regresa 3 funciones(dlg,open_ y close), se ejecuta open_()
        dlg, open_, close = formulario_nuevo_editar_producto(page, on_submit=crear_nuevo_producto, initial=None)
        open_() # Abre la ventana
    ########### FIN nuevo producto ###########

    ########### Editar producto ###########
    # Esta función se ejecuta al hacer click en el botón de editar de una fila
    def inicio_editar_producto(producto: dict):
        async def guardar_edicion_producto(data:dict):
            try:
                # Se conecta a transacciones_api_productos_httpx.py para actualizar el producto
                await update_product(producto["id"], data)
                await show_snackbar(page, "Éxito", "Producto actualizado.", bgcolor=Colors.SUCCESS)
                await actualizar_data()
            except ApiError as ex:
                await show_popup(page, "Error", api_error_to_text(ex))
            except Exception as ex:
                await show_snackbar(page, "Error", str(ex), bgcolor=Colors.DANGER)
        
        # Pasamos el producto original como 'initial' para que el formulario aparezca lleno
        dlg, open_, close = formulario_nuevo_editar_producto(page, on_submit=guardar_edicion_producto, initial=producto)
        open_()
    ########### FIN editar producto ###########

    btn_nuevo = ft.Button("Nuevo producto", icon=ft.Icons.ADD, on_click=inicio_nuevo_producto)

    rows_data: list[dict[str, Any]]=[]
    total_items=0
    total_text = ft.Text("Total de productos: (cargando...)", style=Textos.H4)
    #Encabezados
    columnas=[
        ft.DataColumn(label=ft.Text("Nombre", style=Textos.H4)),
        ft.DataColumn(label=ft.Text("Cantidad", style=Textos.H4)),
        ft.DataColumn(label=ft.Text("Ingreso", style=Textos.H4)),
        ft.DataColumn(label=ft.Text("Min", style=Textos.H4)),
        ft.DataColumn(label=ft.Text("Max", style=Textos.H4)),
        ft.DataColumn(label=ft.Text("Acciones", style=Textos.H4)),
    ]

    #Se definen las filas de la tabla
    data=[]

    #Se crea la tabla con los encabezados(columnas) y los datos de prueba(data)
    tabla=ft.DataTable(
        columns=columnas,
        rows=data,
        width=950,
        heading_row_height=60,
        heading_row_color=Colors.BG,
        data_row_max_height=60,
        data_row_min_height=48
    )

    async def actualizar_data():
        nonlocal rows_data, total_items
        try:
            data = await list_products(limit=100, offset=0)#Se conecta a transacciones_api_productos_httpx.py
            total_items=int(data.get("total", 0))
            total_text.value ="Total de productos: "+str(total_items)
            rows_data=data.get("items", []) or []
            actualizar_filas()
        except Exception as ex:
            await show_snackbar(page, "Error", str(ex),bgcolor=Colors.DANGER)

    def actualizar_filas():
        nuevas_filas=[]
        for p in rows_data:
            nuevas_filas.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(p.get("name", ""))),
                        ft.DataCell(ft.Text(str(p.get("quantity", "")))),
                        ft.DataCell(ft.Text(p.get("ingreso_date", "") or "")),
                        ft.DataCell(ft.Text(str(p.get("min_stock", "")))),
                        ft.DataCell(ft.Text(str(p.get("max_stock", "")))),
                        ft.DataCell(
                            ft.IconButton(
                                icon=ft.Icons.EDIT,
                                icon_color=Colors.SUCCESS,
                                on_click=lambda e, prod=p: inicio_editar_producto(prod)
                            )
                        ),
                    ]
                )
            )
        tabla.rows = nuevas_filas
        page.update()

    page.run_task(actualizar_data)

    contenido = ft.Column(
        spacing=30,
        scroll=ft.ScrollMode.AUTO,
        controls=[btn_nuevo,total_text,ft.Container(content=tabla)] 
    )

    #Se crea una tarjeta con formato para mostrar a la columna
    tarjeta = ft.Container(content=contenido, **Cards.tarjeta)

    #Se crea un contenedor para centrar a la tarjeta anterior
    final=ft.Container(expand=True,alignment=ft.Alignment(0,-1),content=tarjeta)
    return final
