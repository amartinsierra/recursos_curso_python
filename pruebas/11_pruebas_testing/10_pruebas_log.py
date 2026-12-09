import logging
#Orden: debug, info, warning, error y critical
logging.basicConfig(
    filename="aplicacion.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="UTF-8"
)
logging.debug("debugeando")
logging.info("Aplicación iniciada3")
logging.warning("Se ha producido una advertencia3")
logging.error("No se ha podido conectar con la base de datos3")