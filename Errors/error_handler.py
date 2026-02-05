
from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException, BadRequest
from requests import HTTPError
from loguru import logger


"""
Módulo con la configuración de las excepciones utilizadas dentro de la aplicación, cualquier error que se genere
será tratado por esta clase, se imprimirá en log
"""
def add_http_exception_handler(app: Flask):

    @app.errorhandler(HTTPException)
    def handle_http_exception(e):
        if isinstance(e.description, Error):
            logger.error(
                "HTTP Status [{}], Message [{}], Detail [{}]",
                e.code,
                e.description.message,
                e.description.detail
            )
            return jsonify(detail=e.description.message), e.code
        else:
            return jsonify(detail=str(e.description)), e.code

def add_validation_exception_handler(app: Flask):

    @app.errorhandler(BadRequest)
    def handle_validation_error(e):
        logger.error(
            "HTTP Status [{}], Message [{}]",
            418,
            str(e.description)
        )
        return jsonify(mensaje=str(e.description)), 418

def add_http_error_handler(app: Flask):

    @app.errorhandler(HTTPError)
    def handle_requests_http_error(e):
        status_code = e.response.status_code if e.response else 500
        message = e.response.text if e.response else str(e)

        logger.error(
            "HTTP Status [{}], Message [{}]",
            status_code,
            message
        )
        return jsonify(mensaje=message), status_code

def add_exception_handler(app: Flask):

    @app.errorhandler(Exception)
    def handle_generic_exception(e):
        logger.error(
            "HTTP Status [{}], Message [{}], Detail [{}]",
            500,
            "Ocurrió un error no identificado",
            str(e)
        )
        return jsonify(mensaje=str(e)), 500

class Error:
    def __init__(self, message: str, detail=str(), request_id=str()):
        self.message = message
        self.detail = detail
        self.request_id = request_id


class MissingEnvironmentVariable(Exception):
    pass
