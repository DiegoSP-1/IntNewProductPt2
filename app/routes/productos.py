from fastapi import APIRouter, Path, Query
from uuid import UUID
from app.models.producto import ProductCreate,ProductUpdate, ProductOut, ProductList
from app.services.productos_services import list_products, get_product, create_product, update_product, delete_product

router = APIRouter(prefix="/productos")
#http://localhost:8000/products?limit=20&offset=0
#http://localhost:8000/products?limit=-20&offset=-10
#http://localhost:8000/products?limit=abc&offset=abc
#limit es el numero de registros que va a mostrar
#offset es en que regtistro va a comenzar
@router.get("/", response_model=ProductList,name="listar_productos")
def listar_productos(
    limit:int=Query(100, ge=1, le=200),
    offset:int=Query(0, ge=0)
):
    return list_products(limit,offset)

@router.get("/{product_id}", response_model=ProductOut, name="obtener_producto")
def api_get_product(product_id:UUID=Path(...)
                    ):
    return get_product(product_id)

@router.post(
    "/",
    response_model=ProductOut,
    name = "crear_producto"
)
def api_create_product(body:ProductCreate):
    return create_product(body.model_dump(exclude_none=True))

@router.put(
    "/{product_id}",
    response_model=ProductUpdate,
    name = "actualizar_producto"
)
def api_update_product(product_id:UUID, body:ProductUpdate):
    return update_product(product_id, body.model_dump(exclude_none=True))

@router.delete(
    "/{product_id}",
    name = "eliminar_producto"    
)
def api_delete_product(product_id:UUID):
    return 