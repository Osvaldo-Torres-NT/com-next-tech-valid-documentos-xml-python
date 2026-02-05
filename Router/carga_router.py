from flask import Blueprint, request, jsonify
from Models.response import Response
from Services.validacion_cfdi_service import ValidacionCfdiService
from Services.deserialezar_service import DeserialezarService
import base64
from Models.cfdi_validation_response import CfdiValidationResponse
from Services.xml_validacion_service import XmlValidacion

carga_bp = Blueprint('carga', __name__, url_prefix='/api/v1/validm/documento')

def build_response(code, estatus, mensaje, cfdi_id=None):
    return jsonify(Response(code=code, estatus=estatus, mensaje=mensaje, cfdi_id=cfdi_id).dict())


@carga_bp.route('/carga', methods=['POST'])
def carga():
    if request.content_type != 'application/xml':
        return build_response(415, 'UNSUPPORTED_MEDIA_TYPE', 'El contenido debe ser XML'), 415

    xml_data = request.data.decode('utf-8')
    
    if not xml_data.strip():
        return build_response(409, 'CONFLICT', 'El XML es obligatorio'), 409

    response = XmlValidacion.validate_xml(xml_data)
    
    if response[0]:
        return build_response(200, 'OK', 'CFDI válido'),200
    else:
        return build_response(400, 'BAD_REQUEST', response[1]), 400