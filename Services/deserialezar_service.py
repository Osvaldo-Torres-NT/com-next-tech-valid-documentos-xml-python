import base64
from lxml import etree
from typing import Type, TypeVar
from Models.cfdi40 import Comprobante
T = TypeVar('T')

# Normaliza el dict para que los campos que deben ser listas lo sean, y los opcionales ausentes sean None
def normalize_cfdi_dict(d: dict) -> dict:
    # Conceptos (lista de conceptos)
    if 'Conceptos' in d:
        conceptos = d['Conceptos']
        if isinstance(conceptos, dict) and 'Concepto' in conceptos:
            concepto = conceptos['Concepto']
            if isinstance(concepto, list):
                d['Conceptos'] = concepto
            else:
                d['Conceptos'] = [concepto]
        elif isinstance(conceptos, list):
            d['Conceptos'] = conceptos
        else:
            d['Conceptos'] = []
        # Normalizar impuestos dentro de cada concepto
        for concepto in d['Conceptos']:
            if 'Impuestos' in concepto and isinstance(concepto['Impuestos'], dict):
                imp = concepto['Impuestos']
                if 'Traslados' in imp:
                    traslados = imp['Traslados']
                    if isinstance(traslados, dict) and 'Traslado' in traslados:
                        traslado = traslados['Traslado']
                        if isinstance(traslado, list):
                            imp['Traslados'] = traslado
                        else:
                            imp['Traslados'] = [traslado]
                    elif isinstance(traslados, list):
                        imp['Traslados'] = traslados
                    else:
                        imp['Traslados'] = []
            # Descuento opcional en cada concepto
            if 'Descuento' not in concepto:
                concepto['Descuento'] = None
    # Impuestos.Traslados a nivel comprobante
    if 'Impuestos' in d and isinstance(d['Impuestos'], dict):
        imp = d['Impuestos']
        if 'Traslados' in imp:
            traslados = imp['Traslados']
            if isinstance(traslados, dict) and 'Traslado' in traslados:
                traslado = traslados['Traslado']
                if isinstance(traslado, list):
                    imp['Traslados'] = traslado
                else:
                    imp['Traslados'] = [traslado]
            elif isinstance(traslados, list):
                imp['Traslados'] = traslados
            else:
                imp['Traslados'] = []
    # CfdiRelacionados (lista o None)
    if 'CfdiRelacionados' in d:
        cfdis = d['CfdiRelacionados']
        if isinstance(cfdis, dict):
            d['CfdiRelacionados'] = [cfdis]
        elif not isinstance(cfdis, list):
            d['CfdiRelacionados'] = []
    else:
        d['CfdiRelacionados'] = None
    # Otros campos opcionales a nivel comprobante
    for field in [
        'InformacionGlobal', 'CondicionesDePago', 'Descuento', 'TipoCambio', 'Confirmacion']:
        if field not in d:
            d[field] = None
    # Emisor y Receptor: campos opcionales
    if 'Emisor' in d and isinstance(d['Emisor'], dict):
        if 'FacAtrAdquirente' not in d['Emisor']:
            d['Emisor']['FacAtrAdquirente'] = None
    if 'Receptor' in d and isinstance(d['Receptor'], dict):
        for field in ['ResidenciaFiscal', 'NumRegIdTrib']:
            if field not in d['Receptor']:
                d['Receptor'][field] = None
    return d

class DeserialezarService:
    @staticmethod
    def base64_decode(data: str) -> str:
        try:
            decoded_bytes = base64.b64decode(data)
            return decoded_bytes.decode('utf-8')
        except Exception as e:
            raise Exception(f"Error in Base64Decode: {e}")

    @staticmethod
    def deserialize_from_xml_string(xml_string: str) -> dict:
        try:
            # Usar lxml para parsear el XML y convertirlo a dict
            root = etree.fromstring(xml_string.encode('utf-8'))
            return DeserialezarService.etree_to_dict(root)
        except Exception as e:
            raise Exception(f"Error al deserializar XML: {e}")

    @staticmethod
    def etree_to_dict(t):
        # Convierte un ElementTree a dict (simple, para CFDI)
        d = {t.tag.split('}', 1)[-1]: {}}
        children = list(t)
        if children:
            dd = {}
            for dc in map(DeserialezarService.etree_to_dict, children):
                for k, v in dc.items():
                    if k in dd:
                        if not isinstance(dd[k], list):
                            dd[k] = [dd[k]]
                        dd[k].append(v)
                    else:
                        dd[k] = v
            d = {t.tag.split('}', 1)[-1]: dd}
        if t.attrib:
            d[t.tag.split('}', 1)[-1]].update(t.attrib)
        if t.text and t.text.strip():
            d[t.tag.split('}', 1)[-1]]['text'] = t.text.strip()
        return d

    @staticmethod
    def deserializar(xml_base64: str) -> Comprobante:
        try:
            xml = DeserialezarService.base64_decode(xml_base64)
            dict_data = DeserialezarService.deserialize_from_xml_string(xml)
            comprobante = Comprobante(**normalize_cfdi_dict(dict_data.get('Comprobante', dict_data)))
            #return dict_to_comprobante(dict_data)
            return comprobante
        except Exception as e:
            raise Exception(f"Error al deserializar base64. {e}")
