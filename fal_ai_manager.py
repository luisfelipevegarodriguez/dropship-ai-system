#!/usr/bin/env python3
"""
FAL.AI IMAGE GENERATION - Alternativa rápida a Flux
Genera imágenes de productos automáticamente para Shopify
"""

import requests
import json
import time
from typing import List, Dict, Optional, Any
from dataclasses import dataclass
from config_dropship import Config


@dataclass
class ImageGenerationRequest:
    """Request para generación de imágenes"""
    prompt: str
    model: str = "flux-pro"
    num_images: int = 1
    image_size: str = "1024x1024"
    num_inference_steps: int = 30


class FalAIManager:
    """
    Manejo de FAL.AI para generación rápida de imágenes
    Más rápido y económico que Flux directamente
    """

    API_ENDPOINT = "https://api.fal.ai/v1/generate"

    def __init__(self, api_key: str = None):
        self.api_key = api_key or Config.FAL_API_KEY
        self.headers = {
            "Authorization": f"Key {self.api_key}",
            "Content-Type": "application/json"
        }

    def generate_product_images(
        self,
        product_name: str,
        description: str,
        num_images: int = 15,
        style: str = "professional"
    ) -> List[str]:
        """
        Genera imágenes profesionales de un producto
        
        Args:
            product_name: Nombre del producto
            description: Descripción del producto
            num_images: Cantidad de imágenes a generar
            style: Estilo (professional, lifestyle, minimalist, etc.)
        
        Returns:
            Lista de URLs de imágenes generadas
        """
        images = []

        # Prompts base para diferentes ángulos/estilos
        prompts = self._generate_prompts(product_name, description, style)

        for i, prompt in enumerate(prompts[:num_images]):
            try:
                print(f"  📸 Generando imagen {i+1}/{min(num_images, len(prompts))}: {product_name}")
                
                image_url = self._call_fal_api(prompt)
                
                if image_url:
                    images.append(image_url)
                    print(f"    ✅ Imagen generada: {image_url[:50]}...")
                
                # Rate limiting
                time.sleep(0.5)
            
            except Exception as e:
                print(f"    ❌ Error generando imagen: {e}")

        return images

    def _generate_prompts(self, product_name: str, description: str, style: str) -> List[str]:
        """Genera múltiples prompts para diferentes ángulos"""
        
        prompts = [
            # White background professional
            f"Professional e-commerce product photography, {product_name}, white background, studio lighting, {style} style, 8K, high quality, Amazon optimized",
            
            # Lifestyle shot
            f"Lifestyle product photography, {product_name} in use, real person using it, {description}, white background, warm lighting, 8K",
            
            # Multiple angles
            f"Product showcase, {product_name}, front view + side view + top view, flat lay, white studio background, professional, {style}",
            
            # Benefits highlight
            f"{product_name}, benefits infographic, icons showing features, {description}, clean design, white background, professional",
            
            # Close-up detail
            f"Close-up product photography, {product_name} details, texture, quality materials visible, studio lighting, 8K, {style}",
            
            # Social media style
            f"TikTok/Instagram product video thumbnail, {product_name}, eye-catching, {description}, trending, vibrant colors, professional",
            
            # Packaging shot
            f"{product_name} product and packaging, unboxing style, white background, lifestyle, {style} photography, 8K",
            
            # Comparison view
            f"{product_name} before-after or use case demo, white background, professional, infographic style, {description}",
            
            # Minimalist
            f"Minimalist product photo, {product_name}, centered, negative space, clean aesthetic, white background, {style}",
            
            # Lifestyle diverse
            f"Diverse lifestyle photography, {product_name} used by different people, inclusive, {description}, warm studio lighting",
            
            # Detail showcase
            f"Product detail showcase, {product_name}, craftsmanship visible, premium materials, studio lighting, professional",
            
            # Action shot
            f"Action shot, {product_name} in use, dynamic, lifestyle, {description}, professional photography, 8K",
            
            # Luxe/premium
            f"Premium luxury product photography, {product_name}, high-end presentation, elegant, {style}, white background, 8K",
            
            # Hero image
            f"Hero/banner image, {product_name}, eye-catching, bold, {description}, professional design, web optimized",
            
            # Packaging detail
            f"{product_name}, packaging design detail, label, quality, professional photography, studio, white background"
        ]

        return prompts

    def _call_fal_api(self, prompt: str) -> Optional[str]:
        """
        Realiza llamada a FAL.AI API
        
        Returns:
            URL de la imagen generada, o None si falla
        """
        try:
            payload = {
                "prompt": prompt,
                "model": "flux-pro",
                "image_size": {
                    "width": 1024,
                    "height": 1024
                },
                "num_inference_steps": 20,
                "guidance_scale": 7.5
            }

            response = requests.post(
                self.API_ENDPOINT,
                headers=self.headers,
                json=payload,
                timeout=60
            )

            response.raise_for_status()
            result = response.json()

            # Retornar URL de imagen generada
            if "images" in result and result["images"]:
                return result["images"][0].get("url")
            
            return None

        except requests.exceptions.RequestException as e:
            print(f"❌ FAL.AI API Error: {e}")
            return None

    def generate_video_thumbnail(
        self,
        product_name: str,
        hook: str,
        num_variations: int = 5
    ) -> List[str]:
        """
        Genera thumbnails para videos de TikTok/Instagram
        
        Args:
            product_name: Nombre del producto
            hook: Hook del video (ej: "4-in-1 tool saves you $200/year")
            num_variations: Variaciones de thumbnails
        
        Returns:
            Lista de URLs de thumbnails
        """
        thumbnails = []

        for i in range(num_variations):
            prompt = f"""
            YouTube/TikTok video thumbnail, product: {product_name}
            Hook: '{hook}'
            Style: Bold, eye-catching, clickable, trending
            Text overlay: Large, readable, {hook[:30]}...
            Colors: Vibrant, contrasting, professional
            High engagement potential
            """

            try:
                url = self._call_fal_api(prompt)
                if url:
                    thumbnails.append(url)
            except:
                pass

            time.sleep(0.5)

        return thumbnails

    def batch_generate_for_nicho(
        self,
        products: List[Dict[str, str]],
        style: str = "professional"
    ) -> Dict[str, List[str]]:
        """
        Genera imágenes para múltiples productos en paralelo
        
        Args:
            products: Lista de dicts con {name, description}
            style: Estilo común para todos
        
        Returns:
            {product_name: [image_urls]}
        """
        results = {}

        print(f"\n🎨 Generando imágenes para {len(products)} productos...")

        for product in products:
            product_name = product.get("name", "Unknown")
            description = product.get("description", "")

            print(f"\n📦 {product_name}")
            
            images = self.generate_product_images(
                product_name=product_name,
                description=description,
                num_images=15,
                style=style
            )

            results[product_name] = images

        return results


class FluxAlternativeProviders:
    """
    Alternativas para si FAL.AI no está disponible
    """

    @staticmethod
    def use_replicate(prompt: str, api_key: str = None) -> Optional[str]:
        """Usa Replicate como fallback"""
        try:
            import replicate
            
            api_key = api_key or Config.REPLICATE_API_KEY
            client = replicate.Client(api_token=api_key)

            output = client.run(
                "black-forest-labs/flux-pro",
                input={"prompt": prompt}
            )

            return output[0] if output else None

        except Exception as e:
            print(f"❌ Replicate Error: {e}")
            return None

    @staticmethod
    def use_bfl_flux(prompt: str, api_key: str = None) -> Optional[str]:
        """Usa Flux directamente vía BFL"""
        try:
            import http.client

            api_key = api_key or Config.BFL_API_KEY

            conn = http.client.HTTPsConnection("api.bfl.ai")
            
            payload = json.dumps({
                "prompt": prompt,
                "width": 1024,
                "height": 1024,
                "num_inference_steps": 20
            })

            headers = {
                "x-key": api_key,
                "Content-Type": "application/json"
            }

            conn.request("POST", "/v1/flux-pro", payload, headers)
            res = conn.getresponse()
            data = json.loads(res.read().decode("utf-8"))

            return data.get("result", {}).get("url")

        except Exception as e:
            print(f"❌ BFL Flux Error: {e}")
            return None


if __name__ == "__main__":
    # Test
    print("🧪 Testing FAL.AI Image Generation...\n")
    
    fal = FalAIManager()
    
    # Generar imágenes para producto demo
    images = fal.generate_product_images(
        product_name="Smart Water Bottle",
        description="Temperature-controlled water bottle with app integration",
        num_images=5
    )
    
    print(f"\n✅ {len(images)} imágenes generadas:")
    for img in images:
        print(f"  - {img}")
