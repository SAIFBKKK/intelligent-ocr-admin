import sys

print(f"Python: {sys.version}")
try:
    import cv2
    print(f"OpenCV: {cv2.__version__}")
except ImportError:
    print("OpenCV: not installed")
try:
    import fitz
    print(f"PyMuPDF: {fitz.VersionBind}")
except ImportError:
    print("PyMuPDF: not installed")
