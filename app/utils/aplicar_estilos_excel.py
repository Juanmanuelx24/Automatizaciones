""" from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment, Border, Side, numbers
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter

def aplicar_estilos_excel(ruta_archivo):
    wb = load_workbook(ruta_archivo)
    ws = wb.active

    # Estilos básicos
    bold_font = Font(bold=True)
    center_alignment = Alignment(horizontal='center', vertical='center')
    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )

    max_row = ws.max_row
    max_col = ws.max_column
    col_letter_end = get_column_letter(max_col)
    data_range = f"A1:{col_letter_end}{max_row}"

    # Aplicar estilo a cada celda
    for row in ws.iter_rows(min_row=1, max_row=max_row, min_col=1, max_col=max_col):
        for cell in row:
            cell.alignment = center_alignment
            cell.border = thin_border
            if cell.row == 1:
                cell.font = bold_font

    # Ajustar ancho de columnas automáticamente
    for col in ws.columns:
        max_length = 0
        col_letter = get_column_letter(col[0].column)
        for cell in col:
            if cell.value:
                max_length = max(max_length, len(str(cell.value)))
        ws.column_dimensions[col_letter].width = max_length + 4

    # Formato decimal con separador de miles
    columnas_a_formatear = ["Subtotal", "IVA", "Total"]
    encabezados = [cell.value for cell in ws[1]]
    for col_name in columnas_a_formatear:
        if col_name in encabezados:
            col_idx = encabezados.index(col_name) + 1
            for row in range(2, max_row + 1):
                cell = ws.cell(row=row, column=col_idx)
                if isinstance(cell.value, (int, float)):
                    cell.number_format = '#,##0.00'

    # Eliminar tabla existente si ya existe
    if "Facturas" in ws.tables:
        del ws.tables["Facturas"]

    # Crear tabla de Excel
    table = Table(displayName="Facturas", ref=data_range)
    style = TableStyleInfo(
        name="TableStyleMedium9",
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False
    )
    table.tableStyleInfo = style
    ws.add_table(table)

    wb.save(ruta_archivo)
 """