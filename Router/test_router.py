from flask import Blueprint, jsonify
from Models.response import Response

test_bp = Blueprint('test', __name__, url_prefix='/api/v1/validm/documento')

def build_response(code, estatus, mensaje, cfdi_id=None):
    return Response(code=code, estatus=estatus, mensaje=mensaje, cfdi_id=cfdi_id).dict()

@test_bp.route('/test', methods=['GET'])
def test():
    return jsonify(build_response(200, 'OK', 'API funcionando correctamente')), 200
