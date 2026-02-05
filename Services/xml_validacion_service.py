
from Router.test_router import build_response
from Services.deserialezar_service import DeserialezarService
from Services.validacion_cfdi_service import ValidacionCfdiService
from Services.validacion_complemento import valida_complemento_40
from Services.validacion_fiscal_services import consulta_factura_sat, validacion_fiscal_lista_negra
from Services.xml_format_validacion import XmlFormatValidacion
from Services.validacion_negocio_services import valida_rfc_receptor
from Models.cfdi_validation_response import CfdiValidationResponse
from Models.load_document_data_model import loadDocumentDataModel
import base64
from flask import Blueprint, request, jsonify
from Models.response import Response
from datetime import datetime
import asyncio


def build_response(code, estatus, mensaje, cfdi_id=None):
    if hasattr(mensaje, 'get_data'):
        mensaje = mensaje.get_data(as_text=True)
    return Response(code=code, estatus=estatus, mensaje=str(mensaje), cfdi_id=cfdi_id).dict()


class XmlValidacion:
    @staticmethod
    def validate_xml(xml_data: str):
        if not xml_data.strip():
            return False, "El campo 'xml' es requerido"

        try:
            resultadoValidacion = ValidacionCfdiService.validacion_estructura(xml_data)
            
            xml_base64 = base64.b64encode(xml_data.encode('utf-8')).decode('utf-8')
            comprobante = DeserialezarService.deserializar(xml_base64)
            
            #rfc_receptor = comprobante.Receptor.Rfc
            model_negocio = loadDocumentDataModel(rfc_receptor=comprobante.Receptor.Rfc)
            
            # Validación receptor
            negocio_valid = valida_rfc_receptor(model_negocio.rfc_receptor)
            
            # Validación complemento 4.0
            #complemento_valid = valida_complemento_40(comprobante)
            
            # Validación lista negra
            lista_negra = validacion_fiscal_lista_negra(negocio_valid.validacion)
            
            #validadion de Sello 
            sello = consulta_factura_sat(comprobante.Emisor.Rfc, comprobante.Receptor.Rfc, comprobante.CfdiRelacionados.CfdiRelacionado[0].UUID, comprobante.Total)
            
            is_valid = resultadoValidacion.Passed
            message = resultadoValidacion.Message
            response = CfdiValidationResponse(
                IsValid=is_valid,
                Message=message,
                ValidationDetails=[resultadoValidacion],
                ProcessedAt=datetime.utcnow()
            )
            if response.IsValid:
                return True, build_response(200, 'OK', 'CFDI válido')
            else:
                return False, build_response(400, 'BAD_REQUEST', 'CFDI inválido')
        except Exception as e:
            return False, build_response(500, 'ERROR', f'Error al procesar el documento: {str(e)}')

