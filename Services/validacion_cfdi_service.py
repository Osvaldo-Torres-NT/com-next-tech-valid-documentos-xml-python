
from lxml import etree
from Models.cfdi_validation_response import ValidationDetail
from Models.response import Response


CFDI_NAMESPACE = "http://www.sat.gob.mx/cfd/4"

class ValidacionCfdiService:
    @staticmethod
    def validacion_estructura(xml_content: str) -> ValidationDetail:
        validation = ValidationDetail()
        response = Response()
        try:
            # Intentar parsear el XML
            try:
                root = etree.fromstring(xml_content.encode('utf-8'))
            except Exception as ex:
                validation.Passed = False
                validation.Message = f"XML mal formado: {ex}" 
                validation.ErrorCode = "MALFORMED_XML"
                return validation

            # Validar elemento raíz
            if root.tag.split('}', 1)[-1] != "Comprobante":
                validation.Passed = False
                validation.Message = "El elemento raíz debe ser 'Comprobante'"
                validation.ErrorCode = "INVALID_ROOT_ELEMENT"
                return validation

            # Validar namespace
            ns = root.nsmap.get(None) or root.nsmap.get('cfdi')
            if ns != CFDI_NAMESPACE:
                validation.Passed = False
                validation.Message = f"Namespace CFDI incorrecto. Se esperaba: {CFDI_NAMESPACE}, se encontró: {ns}"
                validation.ErrorCode = "INVALID_NAMESPACE"
                return validation

            # Validar atributo Version
            version = root.attrib.get("Version")
            if version != "4.0":
                validation.Passed = False
                validation.Message = f"Versión incorrecta. Se esperaba 4.0, se encontró: {version}"
                validation.ErrorCode = "INVALID_VERSION"
                return validation

            # Validar elementos obligatorios
            required_elements = ["Emisor", "Receptor", "Conceptos"]
            for element_name in required_elements:
                found = False
                for child in root:
                    if child.tag.split('}', 1)[-1] == element_name:
                        found = True
                        break
                if not found:
                    validation.Passed = False
                    validation.Message = f"Elemento obligatorio faltante: {element_name}"
                    validation.ErrorCode = f"MISSING_{element_name.upper()}"
                    return validation

            # Validar atributos obligatorios del Comprobante
            required_attributes = [
                "Fecha", "Folio", "FormaPago", "SubTotal",
                "Total", "Moneda", "TipoDeComprobante", "LugarExpedicion"
            ]
            for attr_name in required_attributes:
                attr = root.attrib.get(attr_name)
                if attr is None or not attr.strip():
                    validation.Passed = False
                    validation.Message = f"Atributo obligatorio faltante o vacío: {attr_name}"
                    validation.ErrorCode = f"MISSING_ATTR_{attr_name.upper()}"
                    return validation

            validation.Passed = True
            validation.Message = "Estructura CFDI 4.0 válida"
            return validation
        except Exception as ex:
            validation.Passed = False
            validation.Message = f"Error inesperado: {ex}"
            validation.ErrorCode = "UNEXPECTED_ERROR"
            return validation
