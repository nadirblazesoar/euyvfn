# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from pdf2docx import Converter

def convert_pdf_to_docx(input_path, output_path):
    cv = Converter(input_path)
    cv.convert(output_path, start=0, end=None)
    cv.close()
