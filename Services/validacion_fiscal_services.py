from typing import Any, Dict
from Entities.validacion_lista_negra import ValidacionListaNegra, ResponseListaNegra
import requests
from xml.etree import ElementTree as ET
from Services.validacion_negocio_services import valida_cdr_url, valida_soap_action

def validacion_fiscal_lista_negra(rfc_receptor: str) -> ResponseListaNegra:
    body = ValidacionListaNegra(rfc=rfc_receptor)

    url = "https://us-central1-com-next-technologies-big-data.cloudfunctions.net/com-next-tech-api-audit-data_engine_lista_negra"
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(
            url,
            json=body.dict(),
            headers=headers,
            timeout=30
        )
        response.raise_for_status()

        if response.headers.get("Content-Type", "").startswith("application/json"):
            data = response.json()
            return ResponseListaNegra.parse_obj(data)
        else:
            print("Respuesta no es JSON:", response.text)
            return ResponseListaNegra(existe=None, detalle=None)

    except Exception as e:
        print(f"Error en la petición: {e}")
        return ResponseListaNegra(existe=None, detalle=None)


def consulta_factura_sat(rfc_emisor: str, rfc_receptor: str, folio_fiscal: str, total: float) -> Dict[str, Any]:
    """
    Consulta una factura en el SAT
    """
    
    rfc_emisor = rfc_emisor.replace("&", "&amp;")
    rfc_receptor = rfc_receptor.replace("&", "&amp;")
    
    soap_body = f"""<soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:tem="http://tempuri.org/">
        <soapenv:Header/>
        <soapenv:Body>
            <tem:Consulta>
                <tem:expresionImpresa><![CDATA[?re={rfc_emisor}&rr={rfc_receptor}&tt={total}&id={folio_fiscal}]]></tem:expresionImpresa>
            </tem:Consulta>
        </soapenv:Body>
    </soapenv:Envelope>"""
    
    soap_action = valida_soap_action()  
    cdr_url = valida_cdr_url()       
    
    if not soap_action or not cdr_url:
        raise ValueError("No se pudieron obtener los endpoints del SAT")
    
    headers = {
        "Content-Type": "text/xml; charset=utf-8",
        "Accept": "text/xml",
        "SOAPAction": soap_action
    }
    
    try:
        response = requests.post(
            cdr_url,
            data=soap_body.encode("utf-8"),
            headers=headers,
            timeout=30
        )
        response.raise_for_status() 
        
        return parsear_respuesta_sat(response.text)
        
    except requests.exceptions.RequestException as e:
        raise Exception(f"Error de conexión con el SAT: {e}")
    except ET.ParseError as e:
        raise Exception(f"Error parseando respuesta XML: {e}")

def parsear_respuesta_sat(xml_text: str) -> Dict[str, Any]:
    """
    Parsea la respuesta XML del SAT
    """
    try:
        root = ET.fromstring(xml_text)
        
        namespaces = {
            'soap': 'http://schemas.xmlsoap.org/soap/envelope/',
            'dc': 'http://schemas.datacontract.org/2004/07/Sat.Cfdi.Negocio.ConsultaCfdi.Servicio'
        }
        
        codigo_estatus = root.findtext('.//dc:CodigoEstatus', '', namespaces)
        es_cancelable = root.findtext('.//dc:EsCancelable', '', namespaces)
        estado = root.findtext('.//dc:Estado', '', namespaces)
        
        # Si no encuentra con el namespace dc, intentar sin namespace
        if not all([codigo_estatus, es_cancelable, estado]):
            codigo_estatus = root.findtext('.//CodigoEstatus', '')
            es_cancelable = root.findtext('.//EsCancelable', '')
            estado = root.findtext('.//Estado', '')
        
        return {
            'CodigoEstatus': codigo_estatus.strip() if codigo_estatus else '',
            'EsCancelable': es_cancelable.strip() if es_cancelable else '',
            'Estado': estado.strip() if estado else '',
            'XML_Completo': xml_text  
        }
        
    except Exception as e:
        raise Exception(f"Error parseando respuesta SAT: {e}")