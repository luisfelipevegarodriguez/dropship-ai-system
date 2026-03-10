#!/usr/bin/env python3
"""
SHOPIFY INTEGRATION - Automación de tienda
Crear productos, gestionar inventario, procesar órdenes
"""

import requests
import json
from typing import Optional, List, Dict, Any
from dataclasses import dataclass
from config_dropship import Config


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
    """Cliente API para Shopify"""

    def __init__(self, store_url: str = None, access_token: str = None):
        """
        Inicializa cliente Shopify
        
        Args:
            store_url: URL de la tienda (ej: store.myshopify.com)
            access_token: Token de acceso Admin API
        """
        self.store_url = store_url or Config.SHOPIFY_STORE_URL
        self.access_token = access_token or Config.SHOPIFY_ACCESS_TOKEN
        self.api_version = Config.SHOPIFY_API_VERSION
        self.base_url = f"https://{self.store_url}/admin/api/{self.api_version}"

        self.headers = {
            "X-Shopify-Access-Token": self.access_token,
            "Content-Type": "application/json",
        }

    def _request(self, method: str, endpoint: str, data: Dict = None) -> Dict:
        """Realiza request a Shopify API"""
        url = f"{self.base_url}/{endpoint}"
        
        try:
            if method == "GET":
                response = requests.get(url, headers=self.headers)
            elif method == "POST":
                response = requests.post(url, headers=self.headers, json=data)
            elif method == "PUT":
                response = requests.put(url, headers=self.headers, json=data)
            elif method == "DELETE":
                response = requests.delete(url, headers=self.headers)
            
            response.raise_for_status()
            return response.json() if response.text else {}
        
        except requests.exceptions.RequestException as e:
            print(f"❌ Shopify API Error: {e}")
            return {"error": str(e)}

    # ==================== PRODUCTOS ====================

    def create_product(self, product: ShopifyProduct) -> Dict[str, Any]:
        """Crea un nuevo producto en Shopify"""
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

        return self._request("POST", "products.json", payload)

    def update_product_price(self, product_id: str, new_price: float) -> Dict:
        """Actualiza el precio de un producto"""
        payload = {
            "product": {
                "id": f"gid://shopify/Product/{product_id}",
                "variants": [{"price": new_price}]
            }
        }
        return self._request("PUT", f"products/{product_id}.json", payload)

    def get_product(self, product_id: str) -> Dict:
        """Obtiene detalles de un producto"""
        return self._request("GET", f"products/{product_id}.json")

    def list_products(self, limit: int = 50, status: str = "active") -> Dict:
        """Lista todos los productos"""
        return self._request("GET", f"products.json?limit={limit}&status={status}")

    def delete_product(self, product_id: str) -> Dict:
        """Elimina un producto"""
        return self._request("DELETE", f"products/{product_id}.json")

    # ==================== ÓRDENES ====================

    def get_orders(self, status: str = "any", limit: int = 50) -> Dict:
        """Obtiene órdenes"""
        return self._request("GET", f"orders.json?status={status}&limit={limit}")

    def get_order(self, order_id: str) -> Dict:
        """Obtiene detalles de una orden"""
        return self._request("GET", f"orders/{order_id}.json")

    def fulfill_order(self, order_id: str, line_items: List[Dict]) -> Dict:
        """Marca una orden como cumplida"""
        payload = {
            "fulfillment": {
                "line_items": line_items,
                "tracking_info": {"number": "1000000000"}
            }
        }
        return self._request("POST", f"orders/{order_id}/fulfillments.json", payload)

    # ==================== INVENTARIO ====================

    def update_inventory(self, variant_id: str, quantity: int, location_id: str = None) -> Dict:
        """Actualiza inventario de un variant"""
        location_id = location_id or Config.SHOPIFY_INVENTORY_LOCATION_ID
        
        payload = {
            "inventory_item_id": variant_id,
            "available_adjustment": quantity,
            "location_id": location_id
        }
        return self._request("POST", "inventory_levels/adjust.json", payload)

    def get_inventory_levels(self, product_id: str) -> Dict:
        """Obtiene niveles de inventario"""
        return self._request("GET", f"products/{product_id}/inventory_levels.json")

    # ==================== CLIENTES ====================

    def get_customers(self, limit: int = 50) -> Dict:
        """Lista clientes"""
        return self._request("GET", f"customers.json?limit={limit}")

    def create_customer(self, email: str, first_name: str, last_name: str) -> Dict:
        """Crea un cliente"""
        payload = {
            "customer": {
                "email": email,
                "first_name": first_name,
                "last_name": last_name,
                "accepts_marketing": True,
            }
        }
        return self._request("POST", "customers.json", payload)

    # ==================== COLECCIONES ====================

    def create_collection(self, title: str, handle: str, description: str = "") -> Dict:
        """Crea una colección (para agrupar productos)"""
        payload = {
            "smart_collection": {
                "title": title,
                "handle": handle,
                "body_html": description,
                "published": True,
            }
        }
        return self._request("POST", "smart_collections.json", payload)

    def list_collections(self) -> Dict:
        """Lista todas las colecciones"""
        return self._request("GET", "smart_collections.json")

    # ==================== WEBHOOKS ====================

    def register_webhook(self, topic: str, address: str) -> Dict:
        """Registra un webhook (producto creado, orden procesada, etc.)"""
        payload = {
            "webhook": {
                "topic": topic,
                "address": address,
                "format": "json"
            }
        }
        return self._request("POST", "webhooks.json", payload)

    def list_webhooks(self) -> Dict:
        """Lista webhooks registrados"""
        return self._request("GET", "webhooks.json")


class ShopifyMultiStore:
    """Gestor de múltiples tiendas Shopify"""

    def __init__(self):
        """Inicializa con todas las tiendas configuradas"""
        self.stores = {}
        self._load_stores()

    def _load_stores(self):
        """Carga todas las tiendas del .env"""
        # Tienda principal
        if Config.SHOPIFY_STORE_URL:
            self.stores["store_1"] = ShopifyAPI(
                Config.SHOPIFY_STORE_URL,
                Config.SHOPIFY_ACCESS_TOKEN
            )

        # Tiendas adicionales
        if Config.SHOPIFY_STORE_2_URL:
            self.stores["store_2"] = ShopifyAPI(
                Config.SHOPIFY_STORE_2_URL,
                Config.SHOPIFY_STORE_2_TOKEN
            )

        if Config.SHOPIFY_STORE_3_URL:
            self.stores["store_3"] = ShopifyAPI(
                Config.SHOPIFY_STORE_3_URL,
                Config.SHOPIFY_STORE_3_TOKEN
            )

    def create_product_all_stores(self, product: ShopifyProduct) -> Dict[str, Dict]:
        """Crea un producto en todas las tiendas"""
        results = {}
        for store_name, api in self.stores.items():
            try:
                result = api.create_product(product)
                results[store_name] = {"status": "success", "data": result}
                print(f"✅ Producto creado en {store_name}")
            except Exception as e:
                results[store_name] = {"status": "error", "data": str(e)}
                print(f"❌ Error en {store_name}: {e}")
        
        return results

    def sync_products_across_stores(self, product_id: str, source_store: str = "store_1") -> Dict:
        """Sincroniza un producto entre tiendas"""
        # Obtener del store origen
        source_api = self.stores[source_store]
        product = source_api.get_product(product_id)

        if "error" in product:
            return {"error": f"No se pudo obtener producto de {source_store}"}

        # Crear en otros stores
        results = {}
        for store_name, api in self.stores.items():
            if store_name != source_store:
                result = api.create_product(product)
                results[store_name] = result

        return results

    def get_status(self) -> Dict:
        """Obtiene status de todas las tiendas"""
        status = {}
        for store_name, api in self.stores.items():
            products = api.list_products(limit=1)
            status[store_name] = {
                "url": api.store_url,
                "products_configured": "product" in products
            }
        return status


if __name__ == "__main__":
    # Test de conexión
    print("🔌 Testeando conexión Shopify...")
    
    api = ShopifyAPI()
    products = api.list_products(limit=5)
    
    if "products" in products:
        print(f"✅ Conexión exitosa. {len(products['products'])} productos encontrados.")
    else:
        print(f"❌ Error de conexión: {products.get('error', 'Unknown')}")

    # Multi-store status
    print("\n📦 Status de Tiendas:")
    multi = ShopifyMultiStore()
    for store, status in multi.get_status().items():
        print(f"  {store}: {status}")
