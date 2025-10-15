# my_resource/my_doc.py

def read_file_function():
    with open("doc/my_python_file.py") as file:
        content = file.read()
    return content


def read_file_function_dynamic(path: str):
    with open(f"doc/{path}") as file:
        content = file.read()
    return content