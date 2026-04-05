import sys
from os import getcwd, path, environ

sys.path.insert(0, getcwd())

from ai_imager import web_interface as web
from flask import Flask

web.app_data_dir = path.join(getcwd(), "contents")

from argparse import Namespace

args = Namespace(
    key=environ.get("OPENAI_API_KEY"),
    key_path=None,
    cookie_file=None,
    debug=False,
    thread=True,
    host=True,
)

web.API(
    args=args,
    port=5000,
    debug=False,
    host=True,
    threaded=True,
)
