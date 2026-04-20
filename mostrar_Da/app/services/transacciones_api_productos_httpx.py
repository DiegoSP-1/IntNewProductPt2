#app/services/transacciones_api_productos_httpx.py
import httpx
from app.components.error import ApiError

BASE ="http://localhost:8000/productos"
TIME_OUT=10

async def list_products(limit:int=20, offset:int=0) -> dict:
    async with httpx.AsyncClient() as client:
        try:
            r = await client.get(f"{BASE}/", params={"limit":limit, "offset":offset}, timeout=TIME_OUT)
            if 200 <= r.status_code < 300:
                return r.json() if r.content else {}
            try:
                payload = r.json()
            except:
                payload = r.text
            raise ApiError(f"Error {r.status_code}", r.status_code, payload)
        except httpx.RequestError as e:
            raise ApiError("Error de conexión", 0, str(e))

async def get_product(product_id:str) -> dict:
    async with httpx.AsyncClient() as client:
        try:
            r = await client.get(f"{BASE}/{product_id}", timeout=TIME_OUT)
            if 200 <= r.status_code < 300:
                return r.json() if r.content else {}
            try:
                payload = r.json()
            except:
                payload = r.text
            raise ApiError(f"Error {r.status_code}", r.status_code, payload)
        except httpx.RequestError as e:
            raise ApiError("Error de conexión", 0, str(e))

async def create_product(data:dict)->dict:
    async with httpx.AsyncClient() as client:
        try:
            r = await client.post(f"{BASE}/", json=data, timeout=TIME_OUT)
            if 200 <= r.status_code < 300:
                return r.json() if r.content else {}
            try:
                payload = r.json()
            except:
                payload = r.text
            raise ApiError(f"Error {r.status_code}", r.status_code, payload)
        except httpx.RequestError as e:
            raise ApiError("Error de conexión", 0, str(e))

async def update_product(product_id:str, data:dict)->dict:
    async with httpx.AsyncClient() as client:
        try:
            r = await client.put(f"{BASE}/{product_id}", json=data, timeout=TIME_OUT)
            if 200 <= r.status_code < 300:
                return r.json() if r.content else {}
            try:
                payload = r.json()
            except:
                payload = r.text
            raise ApiError(f"Error {r.status_code}", r.status_code, payload)
        except httpx.RequestError as e:
            raise ApiError("Error de conexión", 0, str(e))

async def delete_product(product_id:str):
    async with httpx.AsyncClient() as client:
        try:
            r = await client.delete(f"{BASE}/{product_id}", timeout=TIME_OUT)
            if 200 <= r.status_code < 300:
                return r.json() if r.content else {}
            try:
                payload = r.json()
            except:
                payload = r.text
            raise ApiError(f"Error {r.status_code}", r.status_code, payload)
        except httpx.RequestError as e:
            raise ApiError("Error de conexión", 0, str(e))
