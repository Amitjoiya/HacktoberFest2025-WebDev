# pdf-merge.py
from PyPDF2 import PdfMerger
import sys
if len(sys.argv) < 3:
    print("Usage: python pdf-merge.py file1.pdf file2.pdf output.pdf")
    sys.exit(1)

merger = PdfMerger()
for pdf in sys.argv[1:-1]:
    merger.append(pdf)
merger.write(sys.argv[-1])
merger.close()
print("Merged:", sys.argv[-1])
