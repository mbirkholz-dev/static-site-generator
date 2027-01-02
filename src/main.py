
import os
import shutil

from textnode import *

def clean_up():
    if os.path.exists("public"):
        shutil.rmtree("public")
    return

def copy_static():
    shutil.copytree("static", "public", symlinks=True)

def main():
    clean_up()
    copy_static()
    return

main()
