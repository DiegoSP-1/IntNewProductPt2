from fastapi import requests
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse 

MESSAJES_ERROR ={
    "multiplicacion1_1_10":{
        "num1":{
            "less_than_equal":"El primer para metro tiene que ser menor a 10",
            "greater_than_equal":"El primer parametro tiene que ser mayor a 1",
            "int_parsing":"El primer parametro debe ser un numero",
            "missing":"El primer parametro es requerido"
        },
        "num2":{
            "less_than_equal":"El segundo para metro tiene que ser menor a 10",
            "greater_than_equal":"El segundo parametro tiene que ser mayor a 1",
            "int_parsing":"El segundo parametro debe ser un numero",
            "missing":"El segundo parametro es requerido"
        }
    },
     "listar_products": {
        "limit": {
            "greater_than_equal": "El límite debe ser un número posivo",
            "less_than_equal": "El numero maximo es 200",
            "int_parsing": "El limite ingresado debe de ser numerico, no debe ser texto"
        },
        "offset": {
            "greater_than_equal": "El desplazamiento no debe ser un número negativo",
            "int_parsing": "El offset debe ser un valor numerico, no debe haner texto"
        }
    },
    "crear_producto": {
        "quantity": {
            "greater_than_equal": "No puede haber un valor con número negativo",
            "int_parsing": "La cantidad debe ser un valor entero dentro del limite"

        },
        "max_stock": {
            "greater_than_equal": "El stock maximo no puede contener numeros negativos",
            "int_parsing": "El limite ingresado debe de ser numerico, no debe ser texto"
        },
        "min_stock": {
            "greater_than_equal": "El stock minimo no puede contener numeros negativos",
            "int_parsing": "El limite ingresado debe de ser numerico, no debe ser texto"
        }
    }
}

async def validation_exception_handler(request: requests, exc: RequestValidationError):
    errors=[]#Prepara una lista para almacenar todos los errores
    ruta_obj=request.scope.get("route")
    ruta_name=getattr(ruta_obj,"name","")#Entrega solo el atributo name de la ruta y si no lo encuentra regresa None
    print(ruta_name)
    print(exc.errors())
    for error in exc.errors():
        parametro = error["loc"][-1]#Entrega el parametro que fallo
        tipo = error["type"]#Entrega el tipo de error (ej. greater_than_equal)
        ruta_dicc=MESSAJES_ERROR.get(ruta_name) or {}
        parametro_dicc=ruta_dicc.get(parametro) or {}
        mensaje_dicc=parametro_dicc.get(tipo,f"Error en el parametro {parametro}")
        errors.append(mensaje_dicc)

    return JSONResponse(
        status_code=422,
        content={
            "detalles":errors
        }
    )