"""
Configurações de acesso ao banco.
Cada integrante ajusta a SENHA local. Para não subir sua senha ao GitHub,
você pode definir a variável de ambiente OUVIDORIA_SENHA.
"""
import os

HOST = os.getenv("OUVIDORIA_HOST", "localhost")
USUARIO = os.getenv("OUVIDORIA_USUARIO", "root")
SENHA = os.getenv("OUVIDORIA_SENHA", "72423103")
BANCO = os.getenv("OUVIDORIA_BANCO", "ouvidoria")
