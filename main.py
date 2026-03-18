'''import pdfkit

input_html = "input/HERM_MIGOT_2012_00.html"
generated_pdf = "generated_pdf/generated_pdf.pdf"

pdfkit.from_file(input_html, generated_pdf)'''

import pdfkit

html_file = "input/HERM_MIGOT_2012_00.html"
output_pdf = "generated_pdf/generated_pdf.pdf"

config = pdfkit.configuration(
    wkhtmltopdf=r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
)

pdfkit.from_file(html_file, output_pdf, configuration=config)

print("PDF generated successfully!")