#!/usr/bin/env python3
"""
SHOPIFY INTEGRATION - VERSIÓN OPTIMIZADA
Con retry logic, validación y error handling robusto
"""

import requests
import json
import time
import logging
from typing import Optional, List, Dict, Any
from dataclasses import dataclass
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class ShopifyProduct:
    """Modelo de producto Shopify"""
    title: str
    handle: str
    body_html: str
    vendor: str
    product_type: str
    price: float
    cost: float
    images: List[str]
    tags: List[str]
    collections: List[str] = None

    def validate(self) -> bool:
        """Valida que el producto tenga todos los campos requeridos"""
        required = ['title', 'handle', 'body_html', 'vendor', 'product_type', 'price', 'cost']
        for field in required:
            if not getattr(self, field, None):
                logger.error(f"❌ ShopifyProduct.{field} es requerido")
                return False
        
        if self.price <= 0 or self.cost < 0:
            logger.error(f"❌ Precio ({self.price}) y costo ({self.cost}) inválidos")
            return False
        
        if self.cost >= self.price:
            logger.warning(f"⚠️  Costo ({self.cost}) >= Precio ({self.price}) - Margen 0%")
        
        return True

    def to_graphql(self) -> str:
        """Convierte a formato GraphQL para Shopify"""
        images_input = ",".join([f'{{src: "{img}"}}' for img in self.images])
        return f"""
        {{
            title: "{self.title}"
            handle: "{self.handle}"
            bodyHtml: "{self.body_html}"
            vendor: "{self.vendor}"
            productType: "{self.product_type}"
            variants: [{{
                price: {self.price}
                cost: {self.cost}
            }}]
            images: [{images_input}]
            tags: [{", ".join([f'"{tag}"' for tag in self.tags])}]
        }}
        """


class ShopifyAPI:
    """
    Cliente API optimizado para Shopify
    ✅ Retry logic automática
    ✅ Validación de respuestas
    ✅ Connection pooling
    ✅ Rate limiting
    """

    def __init__(self, store_url: str = None, access_token: str = None, 
                 api_version: str = "2024-01", timeout: int = 30, max_retries: int = 3):
        """
        Inicializa cliente Shopify
        
        Args:
            store_url: URL de la tienda (ej: store.myshopify.com)
            access_token: Token de acceso Admin API (shpat_...)
            api_version: Versión de API (default: 2024-01)
            timeout: Timeout en segundos (default: 30)
            max_retries: Reintentos automáticos (default: 3)
        
        Raises:
            ValueError: Si las credenciales no son válidas
        """
        
        # Validar credenciales
        if not store_url:
            raise ValueError("store_url es requerido")
        if not access_token:
            raise ValueError("access_token es requerido")
        if not access_token.startswith("shpat_"):
            raise ValueError(f"access_token debe empezar con 'shpat_', recibió: {access_token[:20]}")
        
        self.store_url = store_url
        self.access_token = access_token
        self.api_version = api_version
        self.base_url = f"https://{self.store_url}/admin/api/{self.api_version}"
        self.timeout = timeout
        self.max_retries = max_retries

        # Headers
        self.headers = {
            "X-Shopify-Access-Token": self.access_token,
            "Content-Type": "application/json",
        }

        # Session con retry logic
        self.session = requests.Session()
        
        # Configurar retry strategy
        retry_strategy = Retry(
            total=max_retries,
            status_forcelist=[429, 500, 502, 503, 504],  # Códigos HTTP a reintentar
            allowed_methods=["GET", "POST", "PUT", "DELETE"],
            backoff_factor=1  # Exponential backoff: 1, 2, 4, 8... segundos
        )
        
        adapter = HTTPAdapter(max_retries=retry_strategy)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)
        
        logger.info(f"✅ ShopifyAPI initialized: {store_url}")

    def _request(self, method: str, endpoint: str, data: Dict = None) -> Dict:
        """
        Realiza request a Shopify API con validación y error handling
        
        Args:
            method: GET, POST, PUT, DELETE
            endpoint: Ej: "products.json"
            data: Payload (para POST/PUT)
        
        Returns:
            Dict con respuesta JSON
        
        Raises:
            requests.exceptions.RequestException: En caso de error
        """
        
        url = f"{self.base_url}/{endpoint}"
        
        try:
            logger.info(f"📡 {method} {endpoint}")
            
            if method == "GET":
                response = self.session.get(url, headers=self.headers, timeout=self.timeout)
            elif method == "POST":
                response = self.session.post(url, headers=self.headers, json=data, timeout=self.timeout)
            elif method == "PUT":
                response = self.session.put(url, headers=self.headers, json=data, timeout=self.timeout)
            elif method == "DELETE":
                response = self.session.delete(url, headers=self.headers, timeout=self.timeout)
            else:
                raise ValueError(f"Method {method} no soportado")
            
            # Validar status code
            if response.status_code == 401:
                raise requests.exceptions.HTTPError("❌ UNAUTHORIZED - Invalid access token")
            if response.status_code == 403:
                raise requests.exceptions.HTTPError("❌ FORBIDDEN - Insufficient permissions")
            if response.status_code == 404:
                raise requests.exceptions.HTTPError("❌ NOT FOUND - Resource doesn't exist")
            if response.status_code == 429:
                logger.warning("⚠️  RATE LIMITED - Backing off...")
                time.sleep(5)
                return self._request(method, endpoint, data)  # Reintentar
            
            # Verificar que fue exitoso
            response.raise_for_status()
            
            # Parsear respuesta
            if response.text:
                return response.json()
            else:
                return {"status": "success"}
        
        except requests.exceptions.Timeout:
            logger.error(f"❌ TIMEOUT after {self.timeout}s - {url}")
            raise
        
        except requests.exceptions.ConnectionError:
            logger.error(f"❌ CONNECTION ERROR - {url}")
            raise
        
        except requests.exceptions.HTTPError as e:
            logger.error(f"❌ HTTP ERROR: {e}")
            raise
        
        except requests.exceptions.RequestException as e:
            logger.error(f"❌ REQUEST ERROR: {e}")
            raise
        
        except json.JSONDecodeError:
            logger.error(f"❌ INVALID JSON response")
            raise
        
        except Exception as e:
            logger.error(f"❌ UNEXPECTED ERROR: {e}")
            raise

    # ==================== PRODUCTOS ====================

    def create_product(self, product: ShopifyProduct) -> Dict[str, Any]:
        """Crea un nuevo producto en Shopify"""
        
        # Validar
        if not product.validate():
            raise ValueError("ShopifyProduct validation failed")
        
        payload = {
            "product": {
                "title": product.title,
                "handle": product.handle,
                "body_html": product.body_html,
                "vendor": product.vendor,
                "product_type": product.product_type,
                "tags": ",".join(product.tags),
                "images": [{"src": img} for img in product.images],
                "variants": [
                    {
                        "price": product.price,
                        "cost": product.cost,
                    }
                ],
            }
        }

        result = self._request("POST", "products.json", payload)
        
        if "product" in result:
            logger.info(f"✅ Producto creado: {result['product'].get('id')}")
        else:
            logger.error(f"❌ Error creando producto: {result}")
        
        return result

    def update_product_price(self, product_id: str, new_price: float) -> Dict:
        """Actualiza el precio de un producto"""
        
        if new_price <= 0:
            raise ValueError(f"Price debe ser > 0, recibió: {new_price}")
        
        payload = {
            "product": {
                "id": f"gid://shopify/Product/{product_id}",
                "variants": [{"price": new_price}]
            }
        }
        
        result = self._request("PUT", f"products/{product_id}.json", payload)
        logger.info(f"✅ Precio actualizado: {product_id} → ${new_price}")
        
        return result

    def get_product(self, product_id: str) -> Dict:
        """Obtiene detalles de un producto"""
        return self._request("GET", f"products/{product_id}.json")

    def list_products(self, limit: int = 50, status: str = "active") -> Dict:
        """Lista todos los productos"""
        
        if limit > 250:
            logger.warning(f"⚠️  Limit {limit} > 250, reduciendo a 250")
            limit = 250
        
        return self._request("GET", f"products.json?limit={limit}&status={status}")

    def delete_product(self, product_id: str) -> Dict:
        """Elimina un producto"""
        
        logger.warning(f"⚠️  Eliminando producto {product_id}")
        result = self._request("DELETE", f"products/{product_id}.json")
        logger.info(f"✅ Producto eliminado: {product_id}")
        
        return result

    # ==================== ÓRDENES ====================

    def get_orders(self, status: str = "any", limit: int = 50) -> Dict:
        """Obtiene órdenes"""
        return self._request("GET", f"orders.json?status={status}&limit={limit}")

    def get_order(self, order_id: str) -> Dict:
        """Obtiene detalles de una orden"""
        return self._request("GET", f"orders/{order_id}.json")

    def fulfill_order(self, order_id: str, line_items: List[Dict]) -> Dict:
        """Marca una orden como cumplida"""
        
        if not line_items:
            raise ValueError("line_items es requerido")
        
        payload = {
            "fulfillment": {
                "line_items": line_items,
            }
        }
        
        result = self._request("POST", f"orders/{order_id}/fulfillments.json", payload)
        logger.info(f"✅ Orden cumplida: {order_id}")
        
        return result

    # ==================== INVENTARIO ====================

    def update_inventory(self, product_id: str, quantity: int, location_id: str = None) -> Dict:
        """Actualiza inventario de un producto"""
        
        if quantity < 0:
            raise ValueError(f"Quantity debe ser >= 0, recibió: {quantity}")
        
        payload = {
            "inventory_item_id": product_id,
            "available": quantity
        }
        
        return self._request("POST", "inventory_levels/set.json", payload)

    # ==================== UTILIDADES ====================

    def test_connection(self) -> bool:
        """Prueba que la conexión a Shopify sea exitosa"""
        
        try:
            result = self._request("GET", "shop.json")
            if "shop" in result:
                shop_name = result["shop"].get("name", "Unknown")
                logger.info(f"✅ Shopify connection OK: {shop_name}")
                return True
            else:
                logger.error(f"❌ Invalid response: {result}")
                return False
        
        except Exception as e:
            logger.error(f"❌ Shopify connection failed: {e}")
            return False


class ShopifyMultiStore:
    """Maneja múltiples tiendas Shopify"""

    def __init__(self, stores: List[Dict]):
        """
        Inicializa con múltiples stores
        
        Args:
            stores: List of {"url": "...", "token": "...", "name": "..."}
        """
        self.stores = {}
        
        for store in stores:
            store_url = store.get("url")
            token = store.get("token")
            name = store.get("name", store_url)
            
            try:
                self.stores[name] = ShopifyAPI(store_url, token)
                logger.info(f"✅ Store added: {name}")
            except Exception as e:
                logger.error(f"❌ Failed to add store {name}: {e}")

    def create_product_all_stores(self, product: ShopifyProduct) -> Dict[str, Dict]:
        """Crea producto en todas las tiendas"""
        
        results = {}
        
        for store_name, api in self.stores.items():
            try:
                logger.info(f"📍 Creating product in {store_name}...")
                result = api.create_product(product)
                results[store_name] = {"status": "success", "data": result}
            except Exception as e:
                logger.error(f"❌ Failed in {store_name}: {e}")
                results[store_name] = {"status": "error", "error": str(e)}
        
        return results

    def get_status(self) -> Dict:
        """Retorna estado de todas las tiendas"""
        
        status = {}
        
        for store_name, api in self.stores.items():
            try:
                is_connected = api.test_connection()
                status[store_name] = "✅ Connected" if is_connected else "❌ Disconnected"
            except Exception as e:
                status[store_name] = f"❌ Error: {str(e)[:50]}"
        
        return status
