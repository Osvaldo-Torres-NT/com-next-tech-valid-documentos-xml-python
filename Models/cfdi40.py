from typing import Optional, List
from pydantic import BaseModel

class ComprobanteInformacionGlobal(BaseModel):
    Periodicidad: Optional[str]
    Meses: Optional[str]
    Año: Optional[int]

class ComprobanteCfdiRelacionadosCfdiRelacionado(BaseModel):
    UUID: Optional[str]

class ComprobanteCfdiRelacionados(BaseModel):
    CfdiRelacionado: Optional[List[ComprobanteCfdiRelacionadosCfdiRelacionado]]
    TipoRelacion: Optional[str]

class ComprobanteEmisor(BaseModel):
    Rfc: Optional[str]
    Nombre: Optional[str]
    RegimenFiscal: Optional[str]
    FacAtrAdquirente: Optional[str]

class ComprobanteReceptor(BaseModel):
    Rfc: Optional[str]
    Nombre: Optional[str]
    DomicilioFiscalReceptor: Optional[str]
    ResidenciaFiscal: Optional[str]
    NumRegIdTrib: Optional[str]
    RegimenFiscalReceptor: Optional[str]
    UsoCFDI: Optional[str]

class ComprobanteConceptoImpuestosTraslado(BaseModel):
    Base: Optional[float]
    Impuesto: Optional[str]
    TipoFactor: Optional[str]
    TasaOCuota: Optional[str]
    Importe: Optional[float]

class ComprobanteConceptoImpuestos(BaseModel):
    Traslados: Optional[List[ComprobanteConceptoImpuestosTraslado]]

class ComprobanteConcepto(BaseModel):
    ClaveProdServ: Optional[str]
    NoIdentificacion: Optional[str]
    Cantidad: Optional[float]
    ClaveUnidad: Optional[str]
    Unidad: Optional[str]
    Descripcion: Optional[str]
    ValorUnitario: Optional[float]
    Importe: Optional[float]
    Descuento: Optional[float]
    ObjetoImp: Optional[str]
    Impuestos: Optional[ComprobanteConceptoImpuestos]

class ComprobanteImpuestosTraslado(BaseModel):
    Base: Optional[float]
    Impuesto: Optional[str]
    TipoFactor: Optional[str]
    TasaOCuota: Optional[str]
    Importe: Optional[float]

class ComprobanteImpuestos(BaseModel):
    Traslados: Optional[List[ComprobanteImpuestosTraslado]]
    TotalImpuestosTrasladados: Optional[float]

class Comprobante(BaseModel):
    InformacionGlobal: Optional[ComprobanteInformacionGlobal]
    CfdiRelacionados: Optional[List[ComprobanteCfdiRelacionados]]
    Emisor: Optional[ComprobanteEmisor]
    Receptor: Optional[ComprobanteReceptor]
    Conceptos: Optional[List[ComprobanteConcepto]]
    Impuestos: Optional[ComprobanteImpuestos]
    Version: Optional[str]
    Serie: Optional[str]
    Folio: Optional[str]
    Fecha: Optional[str]
    Sello: Optional[str]
    FormaPago: Optional[str]
    NoCertificado: Optional[str]
    Certificado: Optional[str]
    CondicionesDePago: Optional[str]
    SubTotal: Optional[float]
    Descuento: Optional[float]
    Moneda: Optional[str]
    TipoCambio: Optional[float]
    Total: Optional[float]
    TipoDeComprobante: Optional[str]
    Exportacion: Optional[str]
    MetodoPago: Optional[str]
    LugarExpedicion: Optional[str]
    Confirmacion: Optional[str]
