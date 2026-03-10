#!/usr/bin/env python3
"""
GOOGLE SHEETS MANAGER - Dashboard en tiempo real
Sincroniza todas las métricas de dropshipping a Google Sheets
"""

import os
import json
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from datetime import datetime
from config_dropship import Config


@dataclass
class SheetMetrics:
    """Métricas para escribir en Google Sheets"""
    timestamp: str
    nicho: str
    total_revenue: float
    total_spend: float
    roas: float
    margin_percent: float
    products_active: int
    products_killed: int
    kill_rate: float
    avg_order_value: float


class GoogleSheetsManager:
    """
    Integración con Google Sheets
    Actualiza dashboard automáticamente con métricas en tiempo real
    """

    def __init__(self, spreadsheet_id: str = None, credentials_path: str = None):
        """
        Inicializa conexión a Google Sheets
        
        Args:
            spreadsheet_id: ID de la hoja (de la URL)
            credentials_path: Ruta al JSON de credenciales
        """
        self.spreadsheet_id = spreadsheet_id or Config.GOOGLE_SHEETS_ID
        self.credentials_path = credentials_path or "google_credentials.json"
        self.service = self._authenticate()

    def _authenticate(self):
        """Autentica con Google Sheets API"""
        try:
            from google.oauth2.service_account import Credentials
            from googleapiclient.discovery import build

            # Cargar credenciales
            if not os.path.exists(self.credentials_path):
                print(f"⚠️  {self.credentials_path} no encontrado")
                print("   Descárgalo desde: https://console.cloud.google.com/")
                return None

            credentials = Credentials.from_service_account_file(
                self.credentials_path,
                scopes=['https://www.googleapis.com/auth/spreadsheets']
            )

            return build('sheets', 'v4', credentials=credentials)

        except Exception as e:
            print(f"❌ Error autenticando Google Sheets: {e}")
            return None

    def create_dashboard(self):
        """Crea estructura de dashboard en Google Sheets"""
        if not self.service:
            print("❌ No hay autenticación con Google Sheets")
            return False

        try:
            # Crear hojas necesarias
            sheet_names = [
                "Daily Metrics",
                "Products",
                "Campaigns",
                "Revenue Summary",
                "ROAS Tracking"
            ]

            for sheet_name in sheet_names:
                self._create_sheet(sheet_name)

            print("✅ Dashboard creado en Google Sheets")
            return True

        except Exception as e:
            print(f"❌ Error creando dashboard: {e}")
            return False

    def _create_sheet(self, title: str):
        """Crea una nueva hoja en el spreadsheet"""
        try:
            body = {
                "requests": [
                    {
                        "addSheet": {
                            "properties": {"title": title}
                        }
                    }
                ]
            }

            self.service.spreadsheets().batchUpdate(
                spreadsheetId=self.spreadsheet_id,
                body=body
            ).execute()

        except Exception as e:
            print(f"⚠️  Error creando hoja {title}: {e}")

    def write_daily_metrics(self, metrics: List[SheetMetrics]):
        """
        Escribe métricas diarias en Google Sheets
        
        Args:
            metrics: Lista de métricas diarias por nicho
        """
        if not self.service:
            return False

        try:
            # Preparar datos
            values = [
                [
                    m.timestamp,
                    m.nicho,
                    f"${m.total_revenue:.2f}",
                    f"${m.total_spend:.2f}",
                    f"{m.roas:.2f}x",
                    f"{m.margin_percent:.1f}%",
                    m.products_active,
                    m.products_killed,
                    f"{m.kill_rate:.1f}%",
                    f"${m.avg_order_value:.2f}"
                ]
                for m in metrics
            ]

            body = {
                "values": [
                    ["Timestamp", "Nicho", "Revenue", "Spend", "ROAS", "Margin %", 
                     "Active", "Killed", "Kill Rate %", "Avg Order Value"]
                ] + values
            }

            self.service.spreadsheets().values().update(
                spreadsheetId=self.spreadsheet_id,
                range="Daily Metrics!A1",
                valueInputOption="RAW",
                body=body
            ).execute()

            print(f"✅ {len(metrics)} métricas diarias escritas en Google Sheets")
            return True

        except Exception as e:
            print(f"❌ Error escribiendo métricas: {e}")
            return False

    def write_product_performance(self, products: List[Dict[str, Any]]):
        """
        Escribe performance de productos
        
        Args:
            products: Lista de productos con métricas
        """
        if not self.service:
            return False

        try:
            values = [
                [
                    p.get("id"),
                    p.get("title"),
                    p.get("nicho"),
                    p.get("status"),
                    f"${p.get('revenue', 0):.2f}",
                    f"${p.get('spend', 0):.2f}",
                    f"{p.get('roas', 0):.2f}x",
                    f"{p.get('margin', 0):.1f}%",
                    p.get("sales", 0),
                    p.get("created_at", "N/A")
                ]
                for p in products
            ]

            body = {
                "values": [
                    ["ID", "Título", "Nicho", "Status", "Revenue", "Spend", 
                     "ROAS", "Margin %", "Sales", "Created At"]
                ] + values
            }

            self.service.spreadsheets().values().update(
                spreadsheetId=self.spreadsheet_id,
                range="Products!A1",
                valueInputOption="RAW",
                body=body
            ).execute()

            print(f"✅ {len(products)} productos actualizados en Google Sheets")
            return True

        except Exception as e:
            print(f"❌ Error escribiendo productos: {e}")
            return False

    def write_summary(self, summary: Dict[str, Any]):
        """
        Escribe resumen de negocio
        
        Args:
            summary: Diccionario con métricas generales
        """
        if not self.service:
            return False

        try:
            data = [
                ["RESUMEN EJECUTIVO", ""],
                ["Timestamp", datetime.now().isoformat()],
                ["Total Revenue", f"${summary.get('total_revenue', 0):,.2f}"],
                ["Total Spend", f"${summary.get('total_spend', 0):,.2f}"],
                ["Global ROAS", f"{summary.get('global_roas', 0):.2f}x"],
                ["Nichos Activos", summary.get('active_nichos', 0)],
                ["Productos Activos", summary.get('products_active', 0)],
                ["Productos Killed", summary.get('products_killed', 0)],
                ["Promedio Margin %", f"{summary.get('avg_margin', 0):.1f}%"],
                ["Proyección Mensual", f"${summary.get('monthly_projection', 0):,.2f}"],
            ]

            body = {"values": data}

            self.service.spreadsheets().values().update(
                spreadsheetId=self.spreadsheet_id,
                range="Revenue Summary!A1",
                valueInputOption="RAW",
                body=body
            ).execute()

            print("✅ Resumen escrito en Google Sheets")
            return True

        except Exception as e:
            print(f"❌ Error escribiendo resumen: {e}")
            return False

    def create_charts(self):
        """Crea gráficos automáticos en Google Sheets"""
        if not self.service:
            return False

        try:
            # Crear gráfica de ROAS
            requests = [
                {
                    "addChart": {
                        "chart": {
                            "title": "ROAS Diario por Nicho",
                            "basicChart": {
                                "chartType": "LINE",
                                "legendPosition": "BOTTOM_LEGEND",
                                "series": [
                                    {
                                        "targetRange": {
                                            "sheetId": 0,
                                            "rowIndex": 1,
                                            "columnIndex": 4,
                                            "endRowIndex": 100,
                                            "endColumnIndex": 5
                                        }
                                    }
                                ]
                            }
                        }
                    }
                }
            ]

            self.service.spreadsheets().batchUpdate(
                spreadsheetId=self.spreadsheet_id,
                body={"requests": requests}
            ).execute()

            print("✅ Gráficos creados")
            return True

        except Exception as e:
            print(f"⚠️  Error creando gráficos: {e}")
            return True  # No es crítico


class SheetExporter:
    """Utilidad para exportar datos a CSV/Excel desde Google Sheets"""

    @staticmethod
    def export_to_csv(spreadsheet_id: str, sheet_name: str, output_file: str):
        """Exporta una hoja a CSV"""
        try:
            from googleapiclient.discovery import build
            from google.oauth2.service_account import Credentials
            import csv

            credentials = Credentials.from_service_account_file(
                "google_credentials.json",
                scopes=['https://www.googleapis.com/auth/spreadsheets']
            )

            service = build('sheets', 'v4', credentials=credentials)

            values = service.spreadsheets().values().get(
                spreadsheetId=spreadsheet_id,
                range=f"{sheet_name}!A1:Z100"
            ).execute().get('values', [])

            with open(output_file, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerows(values)

            print(f"✅ Datos exportados a {output_file}")
            return True

        except Exception as e:
            print(f"❌ Error exportando a CSV: {e}")
            return False


if __name__ == "__main__":
    # Test
    print("🧪 Testing Google Sheets Manager...\n")
    
    manager = GoogleSheetsManager()
    
    if manager.service:
        # Crear dashboard
        manager.create_dashboard()
        
        # Escribir métricas de ejemplo
        metrics = [
            SheetMetrics(
                timestamp=datetime.now().isoformat(),
                nicho="kitchen_gadgets",
                total_revenue=2500.00,
                total_spend=750.00,
                roas=3.33,
                margin_percent=45.5,
                products_active=8,
                products_killed=12,
                kill_rate=60.0,
                avg_order_value=42.50
            )
        ]
        
        manager.write_daily_metrics(metrics)
        
        print("\n✅ Google Sheets Manager listo para usar")
    else:
        print("⚠️  Configura google_credentials.json para usar Google Sheets")
