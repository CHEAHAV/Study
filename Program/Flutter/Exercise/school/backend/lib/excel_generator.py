"""
ExcelGenerator Class

This class provides a flexible and efficient way to generate, manipulate, and save Excel files (.xlsx) using the openpyxl library.
The class allows adding multiple sheets, setting headers, inserting rows (both static and dynamic), and saving the Excel file to memory or disk.
It also handles the automatic creation of directories when saving files and supports dynamic data insertion based on column mappings.

Attributes:
    filename (str): The name of the Excel file to be saved (default is 'output.xlsx').
    wb (openpyxl.Workbook): The openpyxl Workbook object representing the Excel file.
    ws (openpyxl.worksheet.worksheet.Worksheet): The current active worksheet.
    sheets (dict): A dictionary of sheet names and their corresponding Worksheet objects.
    current_sheet (openpyxl.worksheet.worksheet.Worksheet): The currently active sheet for adding rows and data.

Methods:
    __init__(self, filename="output.xlsx"):
        Initializes the ExcelGenerator object with a new workbook and sets the default sheet to 'Sheet1'.
    
    add_sheet(self, sheet_name):
        Adds a new sheet to the workbook with the given name.
        If the sheet already exists, it will not create a new one.
    
    set_header(self, headers, sheet_name=None):
        Sets the header row for the specified sheet.
        The headers will be centered, bold, and have a yellow background by default.
        If no sheet name is provided, the header is set on the currently active sheet.
    
    add_rows(self, rows_data, headers=None, sheet_name=None):
        Adds multiple rows of data to the specified sheet.
        Each row is represented by a list of values. If headers are provided, they will be set for the sheet.
        If no sheet name is specified, the rows are added to the currently active sheet.
    
    add_dynamic_rows(self, rows_data, column_mapping, sheet_name=None):
        Adds rows of data dynamically by mapping data keys (in dictionaries) to column headers.
        This method is useful when working with data where column names are not fixed and must be mapped to the sheet headers.
        If no sheet name is specified, the rows are added to the currently active sheet.
    
    save_to_memory(self):
        Saves the current workbook to memory (in-memory BytesIO object).
        Returns the Excel file as a BytesIO object, which can be used for in-memory file downloads or API responses.
    
    save_to_file(self, file_name=None):
        Saves the workbook to the specified file path.
        If no file name is provided, the default filename ('output.xlsx') will be used.
        Directories will be created automatically if they do not exist.
    
    get_excel_file(self):
        Generates an in-memory Excel file (as a BytesIO object) for download or API response.

Usage Example:

    excel_gen = ExcelGenerator("example.xlsx")  # Initialize an ExcelGenerator instance
    
    # Add sheets
    excel_gen.add_sheet("Sales")
    excel_gen.add_sheet("Inventory")
    
    # Set headers for 'Sales' sheet
    sales_headers = ["Product ID", "Product Name", "Quantity", "Price"]
    excel_gen.set_header(sales_headers, sheet_name="Sales")
    
    # Add rows to 'Sales' sheet
    sales_data = [
        [101, "Product A", 30, 20.5],
        [102, "Product B", 50, 15.0],
        [103, "Product C", 75, 10.5]
    ]
    excel_gen.add_rows(sales_data, headers=sales_headers, sheet_name="Sales")
    
    # Set headers for 'Inventory' sheet
    inventory_headers = ["Product ID", "Product Name", "Stock"]
    excel_gen.set_header(inventory_headers, sheet_name="Inventory")
    
    # Add rows to 'Inventory' sheet
    inventory_data = [
        [101, "Product A", 100],
        [102, "Product B", 200]
    ]
    excel_gen.add_rows(inventory_data, headers=inventory_headers, sheet_name="Inventory")
    
    # Add dynamic rows to 'Inventory' using column mapping
    inventory_dynamic_data = [
        {"id": 101, "name": "Product A", "stock": 100},
        {"id": 102, "name": "Product B", "stock": 200}
    ]
    column_mapping = {"id": "Product ID", "name": "Product Name", "stock": "Stock"}
    excel_gen.add_dynamic_rows(inventory_dynamic_data, column_mapping, sheet_name="Inventory")
    
    # Apply styles
    excel_gen.apply_style(1, style_type="bold", sheet_name="Sales")  # Apply bold to header row of "Sales"

    # Add borders to a specific range (e.g., A1:D3)
    excel_gen.set_borders("A1:D3", border_type="thin")

    # Add totals for columns 2 (Quantity), 3 (Price), and 4 (Total)
    excel.add_column_totals(columns=[2, 3, 4], data_start_row=2, total_row=len(data) + 3)
    
    # Save the Excel file to disk
    excel_gen.save_to_file()

    # Or get the Excel file in-memory for API response
    excel_file = excel_gen.get_excel_file()
"""


import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

from io import BytesIO
import os

class ExcelGenerator:
    def __init__(self, filename="output.xlsx"):
        """Initializes the ExcelGenerator with a workbook."""
        self.filename = filename
        self.wb = openpyxl.Workbook()
        self.sheets = {}
        self.current_sheet = self.wb.active
        self.current_sheet.title = "Sheet1"
        self.sheets["Sheet1"] = self.current_sheet

    def add_sheet(self, sheet_name):
        """Adds a new sheet if it doesn't already exist."""
        if sheet_name not in self.sheets:
            new_sheet = self.wb.create_sheet(sheet_name)
            self.sheets[sheet_name] = new_sheet
        else:
            self.current_sheet = self.sheets[sheet_name]
    
    def set_title(self, title, merge_range=None, sheet_name=None):
        """Set a title at the top of the sheet."""
        if sheet_name:
            self.current_sheet = self.sheets[sheet_name]
            
        if merge_range:
            # Extract the top-left cell of the merge range
            start_cell = merge_range.split(':')[0]
            self.current_sheet.merge_cells(merge_range)  # Merge cells first
            cell = self.current_sheet[start_cell]  # Access the top-left cell
            cell.value = title  # Set the value for the title
            cell.font = Font(bold=True, size=14)
            cell.alignment = Alignment(horizontal="center", vertical="center")
        else:
            # Set the title in the first cell if no merge range is specified
            cell = self.current_sheet.cell(row=1, column=1)
            cell.value = title
            cell.font = Font(bold=True, size=14)
            cell.alignment = Alignment(horizontal="center", vertical="center")
            
    # def set_header(self, headers, sheet_name=None):
    #     """Sets headers for the specified sheet."""
    #     if sheet_name:
    #         self.current_sheet = self.sheets[sheet_name]
    #     for col_num, header in enumerate(headers, 1):
    #         self.current_sheet.cell(row=1, column=col_num, value=header)
            
    def set_header(self, headers, sheet_name=None):
        """Sets headers for the specified sheet."""
        if sheet_name:
            self.current_sheet = self.sheets[sheet_name]
        
        # Set header row height
        self.current_sheet.row_dimensions[1].height = 25 
        
        # Determine the starting row for headers (row 2 if title exists in row 1)
        header_row = 2 if self.current_sheet.cell(row=1, column=1).value else 1
        header_fill = PatternFill(start_color="eeeeee", end_color="eeeeee", fill_type="solid")
        thin_border = Border(left=Side(style="thin"), right=Side(style="thin"), top=Side(style="thin"), bottom=Side(style="thin"))
        
        if header_row == 2:
            self.current_sheet.row_dimensions[header_row].height = 20
            
        for col_num, header in enumerate(headers, 1):
            cell = self.current_sheet.cell(row=header_row, column=col_num, value=header)
            # Apply bold font, center alignment, fill, and border for headers
            cell.fill = header_fill
            cell.font = Font(bold=True)
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.border = thin_border

    def add_rows(self, rows_data, headers=None, sheet_name=None):
        """Adds multiple rows of data to the specified sheet."""
        if sheet_name:
            self.current_sheet = self.sheets[sheet_name]
        if headers:
            self.set_header(headers, sheet_name)
        for row in rows_data:
            self.current_sheet.append(row)
            

    # def add_dynamic_rows(self, rows_data, column_mapping, sheet_name=None):
    #     """Adds rows of data dynamically based on column mapping."""
    #     if sheet_name:
    #         self.current_sheet = self.sheets[sheet_name]
    #     headers = list(column_mapping.values())
    #     self.set_header(headers, sheet_name)
    #     for row in rows_data:
    #         mapped_row = []
    #         for col in headers:
    #             column_key = list(column_mapping.keys())[list(column_mapping.values()).index(col)]
    #             mapped_row.append(row.get(column_key, None))  # Use None if key is missing
    #         self.current_sheet.append(mapped_row)
    
    def add_dynamic_rows(
        self,
        rows_data,
        column_mapping=None,
        sheet_name=None,
        default_value=None,
        start_row=None,
        cast_types=None,
    ):
        """
        Adds rows of data dynamically based on column mapping.
        
        Args:
            rows_data (list of dict): The data to be added.
            column_mapping (dict): Maps keys in rows_data to column headers.
            sheet_name (str, optional): The sheet to add the rows to.
            default_value: Value to use if a key is missing in a row.
            start_row (int, optional): The row to start inserting data. If not specified, appends data.
            cast_types (dict, optional): A mapping of column keys to types for casting values.
        """
        if sheet_name:
            self.current_sheet = self.sheets[sheet_name]

        # Infer headers if column_mapping is not provided
        if not column_mapping and rows_data:
            column_mapping = {key: key for key in rows_data[0].keys()}

        # Generate headers from column_mapping
        headers = list(column_mapping.values())
        self.set_header(headers, sheet_name)

        # Determine the starting row for data insertion
        row_offset = start_row or (self.current_sheet.max_row + 1)

        # Append data rows
        for row_index, row in enumerate(rows_data, start=row_offset):
            mapped_row = []
            for col_header in headers:
                column_key = list(column_mapping.keys())[list(column_mapping.values()).index(col_header)]
                value = row.get(column_key, default_value)
                # Apply type casting if specified
                if cast_types and column_key in cast_types:
                    try:
                        value = cast_types[column_key](value)
                    except (ValueError, TypeError):
                        value = default_value  # Fallback to default if casting fails
                mapped_row.append(value)
            # Write the mapped row to the Excel sheet
            for col_index, value in enumerate(mapped_row, 1):
                self.current_sheet.cell(row=row_index, column=col_index, value=value)
                
        # Auto fit columns
        for col_idx, column_cells in enumerate(self.current_sheet.columns, start=1):
            max_length = 0
            for cell in column_cells:
                try:
                    if cell.value:
                        max_length = max(max_length, len(str(cell.value)))
                except Exception:
                    pass
                
                # Apply border to each cell in the column
                cell.border = Border(left=Side(style="thin"), right=Side(style="thin"), top=Side(style="thin"), bottom=Side(style="thin"))
            col_letter = get_column_letter(col_idx)
            self.current_sheet.column_dimensions[col_letter].width = max_length + 2


    def add_column_totals(self, columns, data_start_row, total_row, sheet_name=None):
        """Adds totals for specified columns in the current sheet."""
        if sheet_name:
            self.current_sheet = self.sheets[sheet_name]
        for col in columns:
            col_letter = get_column_letter(col)
            formula = f"=SUM({col_letter}{data_start_row}:{col_letter}{total_row - 1})"
            total_cell = self.current_sheet.cell(row=total_row, column=col)
            total_cell.value = formula
            total_cell.font = Font(bold=True)
            total_cell.alignment = Alignment(horizontal="center")
    
    def add_custom_totals(self, totals_row_data, skip_columns=None, sheet_name=None):
        """
        Adds a custom totals row to the worksheet, skipping specified columns.
        
        :param totals_row_data: List of data for the totals row.
        :param skip_columns: List of column indices (1-based) to skip. Defaults to None.
        :param sheet_name: Name of the sheet to add totals to. Defaults to current sheet.
        """
        if sheet_name:
            self.current_sheet = self.sheets[sheet_name]

        # Ensure skip_columns is a set for efficient lookup
        skip_columns = set(skip_columns or [])

        # Determine the row to add totals
        total_row = self.current_sheet.max_row + 1

        # Add totals data to the determined row
        for col_num, value in enumerate(totals_row_data, 1):
            if col_num in skip_columns:
                continue
            cell = self.current_sheet.cell(row=total_row, column=col_num, value=value)
            # Apply bold font and center alignment
            cell.font = Font(bold=True)
            cell.alignment = Alignment(horizontal="center", vertical="center")

    
    def save_to_memory(self):
        """Saves the workbook to memory (in-memory BytesIO object)."""
        from io import BytesIO
        file_stream = BytesIO()
        self.wb.save(file_stream)
        file_stream.seek(0)
        return file_stream

    def save_to_file(self, file_name=None):
        """Saves the workbook to the specified file path."""
        if file_name is None:
            file_name = self.filename
        self.remove_empty_sheets()  # Remove empty sheets before saving
        self.wb.save(file_name)

    def remove_empty_sheets(self):
        """Removes any empty sheets from the workbook."""
        for sheet_name, sheet in list(self.sheets.items()):
            if not self._is_sheet_empty(sheet):
                continue
            del self.sheets[sheet_name]
            self.wb.remove(sheet)

    def _is_sheet_empty(self, sheet):
        """Checks if the sheet is empty (contains no data)."""
        # Check if there is any non-empty cell in the sheet.
        for row in sheet.iter_rows():
            for cell in row:
                if cell.value is not None:
                    return False
        return True
    
    def apply_style(self, row, style_type="bold", sheet_name=None):
        """Apply a style to a row."""
        if sheet_name:
            self.current_sheet = self.sheets[sheet_name]
        for cell in self.current_sheet[row]:
            if style_type == "bold":
                cell.font = Font(bold=True)
            elif style_type == "center":
                cell.alignment = Alignment(horizontal="center", vertical="center")
            elif style_type == "highlight":
                cell.fill = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")
                
    def set_borders(self, range_str, border_type="thin"):
        """Apply borders to a range of cells."""
        thin_border = Border(left=Side(style=border_type), right=Side(style=border_type),
                             top=Side(style=border_type), bottom=Side(style=border_type))
        for row in self.current_sheet[range_str]:
            for cell in row:
                cell.border = thin_border

    def get_excel_file(self):
        """Generates an in-memory Excel file for download or API response."""
        self.remove_empty_sheets()  # Remove empty sheets before saving
        return self.save_to_memory()
