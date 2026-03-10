#!/usr/bin/env python3
"""
DISCORD NOTIFIER - Alertas y reportes en tiempo real
Envía notificaciones de métricas, alerts y reportes a Discord
"""

import requests
import json
from typing import Dict, List, Optional
from datetime import datetime
from config_dropship import Config


class DiscordNotifier:
    """
    Notificador de Discord para alertas y reportes en tiempo real
    Envía embeds con colores, campos estructurados y mentions
    """

    def __init__(
        self,
        webhook_url: str = None,
        bot_token: str = None,
        channel_reports: str = None,
        channel_alerts: str = None
    ):
        """
        Inicializa notificador Discord
        
        Args:
            webhook_url: URL del webhook de Discord
            bot_token: Token del bot (para mensajes directo)
            channel_reports: ID del canal para reportes
            channel_alerts: ID del canal para alertas
        """
        self.webhook_url = webhook_url or Config.DISCORD_WEBHOOK_URL
        self.bot_token = bot_token or Config.DISCORD_BOT_TOKEN
        self.channel_reports = channel_reports or Config.DISCORD_CHANNEL_REPORTS
        self.channel_alerts = channel_alerts or Config.DISCORD_CHANNEL_ALERTS

    def send_daily_report(
        self,
        total_revenue: float,
        total_spend: float,
        global_roas: float,
        products_active: int,
        products_killed: int,
        top_nicho: str,
        alerts: List[str] = None
    ) -> bool:
        """
        Envía reporte diario a Discord
        
        Args:
            total_revenue: Ingresos totales
            total_spend: Gasto total
            global_roas: ROAS global
            products_active: Productos activos
            products_killed: Productos eliminados
            top_nicho: Nicho con mejor performance
            alerts: Lista de alertas importantes
        """
        try:
            # Color según performance
            if global_roas >= 4.0:
                color = 0x00FF00  # Verde - excelente
            elif global_roas >= 2.5:
                color = 0xFFFF00  # Amarillo - bueno
            else:
                color = 0xFF0000  # Rojo - alerta

            embed = {
                "title": "📊 REPORTE DIARIO - DROPSHIP AI",
                "color": color,
                "timestamp": datetime.now().isoformat(),
                "fields": [
                    {
                        "name": "💰 Revenue Total",
                        "value": f"${total_revenue:,.2f}",
                        "inline": True
                    },
                    {
                        "name": "💸 Spend Total",
                        "value": f"${total_spend:,.2f}",
                        "inline": True
                    },
                    {
                        "name": "📈 ROAS Global",
                        "value": f"**{global_roas:.2f}x**",
                        "inline": True
                    },
                    {
                        "name": "📦 Productos Activos",
                        "value": str(products_active),
                        "inline": True
                    },
                    {
                        "name": "💀 Productos Killed",
                        "value": str(products_killed),
                        "inline": True
                    },
                    {
                        "name": "🏆 Top Nicho",
                        "value": top_nicho,
                        "inline": True
                    }
                ]
            }

            # Agregar alertas si hay
            if alerts:
                alerts_text = "\n".join([f"⚠️ {a}" for a in alerts])
                embed["fields"].append({
                    "name": "🚨 ALERTAS",
                    "value": alerts_text,
                    "inline": False
                })

            return self._send_embed(embed, self.channel_reports)

        except Exception as e:
            print(f"❌ Error enviando reporte a Discord: {e}")
            return False

    def send_product_updated(
        self,
        product_id: str,
        product_name: str,
        action: str,
        roas: float,
        revenue: float,
        reason: str = None
    ) -> bool:
        """
        Notifica cuando un producto cambia de status
        
        Args:
            product_id: ID del producto
            product_name: Nombre del producto
            action: "KILLED", "SCALING", "LAUNCHED"
            roas: ROAS actual
            revenue: Revenue generado
            reason: Razón del cambio (opcional)
        """
        try:
            # Color según acción
            colors = {
                "KILLED": 0xFF0000,    # Rojo
                "SCALING": 0x00FF00,   # Verde
                "LAUNCHED": 0x0099FF,  # Azul
                "OPTIMIZING": 0xFFFF00 # Amarillo
            }

            emoji = {
                "KILLED": "💀",
                "SCALING": "📈",
                "LAUNCHED": "🚀",
                "OPTIMIZING": "⚙️"
            }

            embed = {
                "title": f"{emoji.get(action, '❓')} {action}: {product_name}",
                "color": colors.get(action, 0xFFFFFF),
                "fields": [
                    {"name": "Product ID", "value": product_id, "inline": True},
                    {"name": "ROAS", "value": f"**{roas:.2f}x**", "inline": True},
                    {"name": "Revenue", "value": f"${revenue:,.2f}", "inline": True}
                ]
            }

            if reason:
                embed["fields"].append({
                    "name": "Reason",
                    "value": reason,
                    "inline": False
                })

            return self._send_embed(embed, self.channel_alerts)

        except Exception as e:
            print(f"❌ Error notificando actualización: {e}")
            return False

    def send_alert(
        self,
        title: str,
        description: str,
        severity: str = "warning"
    ) -> bool:
        """
        Envía alerta urgente
        
        Args:
            title: Título del alert
            description: Descripción
            severity: "critical", "warning", "info"
        """
        try:
            colors = {
                "critical": 0xFF0000,  # Rojo
                "warning": 0xFFFF00,   # Amarillo
                "info": 0x0099FF       # Azul
            }

            emoji = {
                "critical": "🔴",
                "warning": "⚠️",
                "info": "ℹ️"
            }

            embed = {
                "title": f"{emoji.get(severity, '❓')} ALERT: {title}",
                "description": description,
                "color": colors.get(severity, 0xFFFFFF),
                "timestamp": datetime.now().isoformat()
            }

            return self._send_embed(embed, self.channel_alerts)

        except Exception as e:
            print(f"❌ Error enviando alert: {e}")
            return False

    def send_campaign_launched(
        self,
        product_name: str,
        nicho: str,
        platforms: List[str],
        budget: float,
        target_roas: float
    ) -> bool:
        """Notifica cuando se lanza una nueva campaña"""
        try:
            platforms_str = ", ".join(platforms)

            embed = {
                "title": "🚀 NUEVA CAMPAÑA LANZADA",
                "color": 0x0099FF,
                "fields": [
                    {"name": "Producto", "value": product_name, "inline": False},
                    {"name": "Nicho", "value": nicho, "inline": True},
                    {"name": "Plataformas", "value": platforms_str, "inline": True},
                    {"name": "Presupuesto", "value": f"${budget:.2f}/día", "inline": True},
                    {"name": "Target ROAS", "value": f"{target_roas:.1f}x", "inline": True}
                ],
                "timestamp": datetime.now().isoformat()
            }

            return self._send_embed(embed, self.channel_alerts)

        except Exception as e:
            print(f"❌ Error notificando campaña: {e}")
            return False

    def send_milestone(
        self,
        milestone: str,
        value: float,
        currency: str = "$"
    ) -> bool:
        """Celebra hitos importantes (ej: $1000 revenue, 10 productos)"""
        try:
            embed = {
                "title": "🎉 HITO ALCANZADO",
                "description": f"**{milestone}**: {currency}{value:,.2f}",
                "color": 0xFFD700,  # Oro
                "timestamp": datetime.now().isoformat()
            }

            return self._send_embed(embed, self.channel_reports)

        except Exception as e:
            print(f"❌ Error notificando hito: {e}")
            return False

    def _send_embed(self, embed: Dict, channel_id: str = None) -> bool:
        """
        Envía un embed a Discord
        
        Args:
            embed: Diccionario con estructura de embed
            channel_id: ID del canal (opcional, usa webhook por defecto)
        """
        try:
            if channel_id and self.bot_token:
                # Envía vía bot a canal específico
                url = f"https://discord.com/api/v10/channels/{channel_id}/messages"
                headers = {
                    "Authorization": f"Bot {self.bot_token}",
                    "Content-Type": "application/json"
                }
                payload = {"embeds": [embed]}

                response = requests.post(url, json=payload, headers=headers)
            else:
                # Envía vía webhook
                payload = {"embeds": [embed]}
                response = requests.post(self.webhook_url, json=payload)

            response.raise_for_status()
            return True

        except Exception as e:
            print(f"❌ Error enviando embed: {e}")
            return False

    def send_nicho_summary(
        self,
        nicho: str,
        metrics: Dict
    ) -> bool:
        """Envía resumen de nicho"""
        try:
            embed = {
                "title": f"📍 {nicho.upper()} - RESUMEN",
                "color": 0x9900FF,
                "fields": [
                    {
                        "name": "Revenue",
                        "value": f"${metrics.get('revenue', 0):,.2f}",
                        "inline": True
                    },
                    {
                        "name": "Spend",
                        "value": f"${metrics.get('spend', 0):,.2f}",
                        "inline": True
                    },
                    {
                        "name": "ROAS",
                        "value": f"**{metrics.get('roas', 0):.2f}x**",
                        "inline": True
                    },
                    {
                        "name": "Active Products",
                        "value": str(metrics.get('products_active', 0)),
                        "inline": True
                    },
                    {
                        "name": "Kill Rate",
                        "value": f"{metrics.get('kill_rate', 0):.1f}%",
                        "inline": True
                    },
                    {
                        "name": "Avg Margin",
                        "value": f"{metrics.get('margin', 0):.1f}%",
                        "inline": True
                    }
                ],
                "timestamp": datetime.now().isoformat()
            }

            return self._send_embed(embed, self.channel_reports)

        except Exception as e:
            print(f"❌ Error enviando resumen de nicho: {e}")
            return False


# Función rápida para notificaciones
def quick_alert(title: str, description: str, severity: str = "warning"):
    """Envía alerta rápida a Discord"""
    notifier = DiscordNotifier()
    return notifier.send_alert(title, description, severity)


if __name__ == "__main__":
    # Test
    print("🧪 Testing Discord Notifier...\n")
    
    notifier = DiscordNotifier()
    
    # Enviar alerta de test
    result = notifier.send_alert(
        "Test Alert",
        "Este es un mensaje de test desde Dropship AI",
        "info"
    )
    
    if result:
        print("✅ Mensaje enviado a Discord")
    else:
        print("⚠️  No se pudo enviar mensaje. Verifica DISCORD_WEBHOOK_URL")
