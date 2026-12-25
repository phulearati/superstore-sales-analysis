import os
os.environ["DISABLE_SQLALCHEMY_CEXT_RUNTIME"] = "1"
import importlib

for name in ["numpy", "pandas", "scipy", "matplotlib", "seaborn",
             "sqlalchemy", "pymysql", "cryptography", "plotly", "streamlit"]:
    try:
        importlib.import_module(name)
        print(f"{name:12} OK")
    except Exception as e:
        print(f"{name:12} FAILED -> {str(e)[:80]}")