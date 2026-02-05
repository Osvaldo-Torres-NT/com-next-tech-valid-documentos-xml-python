from sqlalchemy.orm import Session
from sqlalchemy import text, true
from Config.db import session
from Models.cfdi_validation_response import ResponseValidacionLocal

def valida_rfc_receptor(rfc_receptor_comprobante: str) -> ResponseValidacionLocal:
    resp = ResponseValidacionLocal()
    rfc_receptor = None
    try:
        contribute_query = f"SELECT identificador_fiscal FROM corporativo.contribuyente WHERE identificador_fiscal = '{rfc_receptor_comprobante}'"
        contribuyente = session.execute(text(contribute_query)).fetchone()
        rfc_receptor = contribuyente[0]

        if rfc_receptor and rfc_receptor == rfc_receptor_comprobante:
            resp.validacion = rfc_receptor
            resp.tipo_validacion = true
            resp.resultado = True
            resp.mensaje = "El RFC del receptor de la factura es Válido"
        else:
            resp.validacion = 'Incorrecto'
            resp.tipo_validacion = False
            resp.resultado = False
            resp.mensaje = "El RFC receptor de la factura no es permitido"
        return resp
    except Exception as e:
        resp.resultado = False
        resp.mensaje = f"Error en la consulta: {str(e)}"
        resp.tipo_validacion = False
        return resp

def valida_rfc_proveedor_documento_carga(rfc_emisor_comprobante) -> ResponseValidacionLocal:
    resp = ResponseValidacionLocal()
    rfc_emisor = None
    try:
        query = f"SELECT rfc FROM recepcion.proveedor WHERE rfc = '{rfc_emisor_comprobante}'"
        contribuyente = session.execute(text(query)).fetchone()
        rfc_emisor = contribuyente[0]
        if rfc_emisor and rfc_emisor == rfc_emisor_comprobante:
            resp.validacion = rfc_emisor
            resp.tipo_validacion = true
            resp.resultado = True
            resp.mensaje = "El RFC del emisor del proveedor es correcto"
        else:
            resp.validacion = 'Incorrecto'
            resp.tipo_validacion = False
            resp.resultado = False
            resp.mensaje = "El RFC emisor del proveedor de la factura  no es el mismo que el proveedor del pedido"
        return resp
    except Exception as e:
        resp.resultado = False
        resp.mensaje = f"Error en la consulta: {str(e)}"
        resp.tipo_validacion = False
        return resp

def valida_rfc_receptor_complemento(rfc_receptor_comprobante, identificador_fiscal) -> ResponseValidacionLocal:
    resp = ResponseValidacionLocal()
    rfc_receptor = None
    try:
        query = f"SELECT identificador_fiscal FROM corporativo.contribuyente WHERE identificador_fiscal = '{identificador_fiscal}'"
        contribuyente = session.execute(text(query)).fetchone()
        rfc_receptor = contribuyente[0]
        if rfc_receptor and rfc_receptor == rfc_receptor_comprobante:
            resp.validacion = rfc_receptor
            resp.tipo_validacion = true
            resp.resultado = True
            resp.mensaje = "El RFC del receptor de la factura es Válido"
        else:
            resp.validacion = 'Incorrecto'
            resp.tipo_validacion = False
            resp.resultado = False
            resp.mensaje = "El RFC receptor de la factura no es permitido"
        return resp
    except Exception as e:
        resp.resultado = False
        resp.mensaje = f"Error en la consulta: {str(e)}"
        resp.tipo_validacion = False
        return resp

def valida_soap_action() -> str| None:
    try:
        serv = f"SELECT url FROM corporativo.configuracion_endpoints WHERE [key]= 'url_sat_consulta' and identificador_corporativo  = 'b00e8b20-638e-4fe4-baa6-5f8704d0fbbd'"
        soapAction = session.execute(text(serv)).fetchone()
        return soapAction[0] if soapAction else None
    except Exception as e:
        return None

def valida_cdr_url() -> str| None:
    try:
        serv = f"SELECT url FROM corporativo.configuracion_endpoints WHERE [key]= 'url_sat' and identificador_corporativo  = 'b00e8b20-638e-4fe4-baa6-5f8704d0fbbd'"
        cdrURL = session.execute(text(serv)).fetchone()
        return cdrURL[0] if cdrURL else None
    except Exception as e:
        return None
