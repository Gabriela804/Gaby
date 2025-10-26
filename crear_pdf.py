from fpdf import FPDF

# Crear el PDF
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", "B", 16)
pdf.cell(0, 10, "Calendario de Medicación", ln=True, align="C")
pdf.ln(10)

# Agregar detalles
pdf.set_font("Arial", "", 12)
texto_intro = (
    "Inicio del tratamiento: Sábado 25 a las 8:00 p.m.\n"
    "Organizado según indicación médica:\n"
    "- Tylex: 1 cada 8 horas por 7 días\n"
    "- Dolac: 1 cada 8 horas por 3 días\n"
    "- Ciproxina: 1 cada 12 horas por 7 días\n"
)
pdf.multi_cell(0, 8, texto_intro)
pdf.ln(5)

# Tabla de horarios
tabla = [
    ["Día / Hora", "8:00 a.m.", "10:00 a.m.", "4:00 p.m.", "10:00 p.m.", "12:00 a.m."],
    ["Sábado 25", "-", "-", "-", "Ciproxina", "Tylex + Dolac (8 p.m.)"],
    ["Domingo 26", "Tylex + Dolac", "Ciproxina", "Tylex + Dolac", "Ciproxina", "Tylex + Dolac"],
    ["Lunes 27", "Tylex + Dolac", "Ciproxina", "Tylex + Dolac", "Ciproxina", "Tylex + Dolac"],
    ["Martes 28", "Tylex + Dolac (última Dolac)", "Ciproxina", "Tylex", "Ciproxina", "Tylex"],
    ["Miércoles 29", "Tylex", "Ciproxina", "Tylex", "Ciproxina", "Tylex"],
    ["Jueves 30", "Tylex", "Ciproxina", "Tylex", "Ciproxina", "Tylex"],
    ["Viernes 31", "Tylex", "Ciproxina", "Tylex", "Ciproxina", "Tylex"],
    ["Sábado 1", "Tylex", "Ciproxina", "Tylex", "Ciproxina (última)", "Tylex (última 8 p.m.)"]
]

pdf.set_font("Arial", "B", 10)
col_widths = [35, 30, 30, 30, 30, 40]

for row in tabla:
    for i, item in enumerate(row):
        pdf.cell(col_widths[i], 8, item, border=1, align="C")
    pdf.ln(8)

pdf.ln(10)
pdf.set_font("Arial", "I", 10)
pdf.multi_cell(0, 8, "Leyenda:\n- Tylex: cada 8 horas por 7 días\n- Dolac: cada 8 horas por 3 días\n- Ciproxina: cada 12 horas por 7 días")

# Guardar PDF
pdf.output("Calendario_Medicacion.pdf")

print("✅ PDF generado: Calendario_Medicacion.pdf")


pip install fpdf
python crear_pdf.py
