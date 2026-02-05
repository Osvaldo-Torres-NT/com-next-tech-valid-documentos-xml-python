import asyncio
from typing import List
from concurrent.futures import ThreadPoolExecutor
from Models.cfdi40 import Comprobante as comprobante
from Services.validacion_negocio_services import valida_rfc_proveedor_documento_carga, valida_rfc_receptor_complemento


async def valida_complemento_40(comprobante) -> List['comprobante']:
    """
    Valida un complemento de factura versión 4.0
    
    Args:
        doc: Modelo con los datos del documento a validar
        
    Returns:
        List[comprobante]: Lista con los resultados de las validaciones
    """
    
    def ejecutar_validaciones():
        resultados_validacion = []
        
        # Valida existencia documento
        
        # Validación de RFC Proveedor
        validacion_rfc_proveedor = valida_rfc_proveedor_documento_carga(
            comprobante.Emisor.Rfc
        )
        
        # Validación de RFC Receptor
        validacion_rfc_receptor = valida_rfc_receptor_complemento(
            comprobante.Receptor.Rfc, comprobante.Receptor.Rfc
        )
        
        # Validación documentos relacionados
        
        # Validación Tipo Pago
        
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        resultado_rfc_receptor = loop.run_until_complete(validacion_rfc_receptor)
        resultado_rfc_proveedor = loop.run_until_complete(validacion_rfc_proveedor)
        
        loop.close()
        
        resultados_validacion.append(resultado_rfc_receptor)
        resultados_validacion.append(resultado_rfc_proveedor)
        
        return resultados_validacion
    
    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(None, ejecutar_validaciones)
    
    return result