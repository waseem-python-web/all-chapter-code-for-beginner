from pdfdocx import converter

old_pdf =   "Lecture1_py"
new_docs = "new.docs"

abj = converter(old_pdf)
abj.convert(new_docs)
abj.close()