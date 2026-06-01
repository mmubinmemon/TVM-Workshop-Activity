import xlsxwriter

workbook = xlsxwriter.Workbook('tvm_workshop_activities.xlsx')

# Add formats
header_format = workbook.add_format({'bold': True, 'bg_color': '#1e293b', 'font_color': 'white', 'align': 'center', 'valign': 'vcenter', 'border': 1})
input_format = workbook.add_format({'bg_color': '#f1f5f9', 'border': 1})
currency_format = workbook.add_format({'num_format': '$#,##0', 'bg_color': '#f1f5f9', 'border': 1})
percent_format = workbook.add_format({'num_format': '0.0%', 'bg_color': '#f1f5f9', 'border': 1})
res_currency_format = workbook.add_format({'num_format': '$#,##0', 'bold': True, 'border': 1})
text_format = workbook.add_format({'border': 1})

# --- Sheet 1: The Latte Factor ---
ws1 = workbook.add_worksheet('1. The Latte Factor')
ws1.set_column('A:B', 25)
ws1.set_column('C:E', 15)

ws1.write('A1', 'Inputs', header_format)
ws1.write('B1', 'Values', header_format)
ws1.write('A2', 'Monthly Contribution ($)', text_format)
ws1.write_number('B2', 160, currency_format)
ws1.write('A3', 'Annual Interest Rate (%)', text_format)
ws1.write_number('B3', 0.08, percent_format)
ws1.write('A4', 'Years to Grow', text_format)
ws1.write_number('B4', 10, input_format)

ws1.write('A6', 'Outputs', header_format)
ws1.write('B6', 'Values', header_format)
ws1.write('A7', 'Total Principal', text_format)
ws1.write_formula('B7', '=B2*12*B4', res_currency_format)
ws1.write('A8', 'Future Value', text_format)
ws1.write_formula('B8', '=FV(B3/12, B4*12, -B2, 0, 0)', res_currency_format)

# Data table for chart
ws1.write('D1', 'Year', header_format)
ws1.write('E1', 'Principal', header_format)
ws1.write('F1', 'Future Value', header_format)
for i in range(51): # 0 to 50 years
    row = i + 1
    ws1.write_number(row, 3, i) # Year
    ws1.write_formula(row, 4, f'=$B$2*12*D{row+1}', currency_format) # Principal
    ws1.write_formula(row, 5, f'=IF($B$3=0, E{row+1}, FV($B$3/12, D{row+1}*12, -$B$2, 0, 0))', currency_format) # FV

chart1 = workbook.add_chart({'type': 'line'})
chart1.add_series({
    'name': 'Principal Contributed',
    'categories': ['1. The Latte Factor', 1, 3, 51, 3],
    'values': ['1. The Latte Factor', 1, 4, 51, 4],
    'line': {'color': '#3b82f6'}
})
chart1.add_series({
    'name': 'Future Value',
    'categories': ['1. The Latte Factor', 1, 3, 51, 3],
    'values': ['1. The Latte Factor', 1, 5, 51, 5],
    'line': {'color': '#10b981'}
})
chart1.set_title({'name': 'Wealth Growth Over Time'})
chart1.set_x_axis({'name': 'Years'})
chart1.set_y_axis({'name': 'Value ($)'})
ws1.insert_chart('A10', chart1, {'x_scale': 1.5, 'y_scale': 1.2})

# --- Sheet 2: Car Loan Trap ---
ws2 = workbook.add_worksheet('2. Car Loan Trap')
ws2.set_column('A:D', 20)
ws2.write('A1', 'Inputs', header_format)
ws2.write('B1', 'Option A (3-Yr)', header_format)
ws2.write('C1', 'Option B (6-Yr)', header_format)
ws2.write('A2', 'Car Price ($)', text_format)
ws2.write_number('B2', 25000, currency_format)
ws2.write_number('C2', 25000, currency_format)
ws2.write('A3', 'Interest Rate (%)', text_format)
ws2.write_number('B3', 0.045, percent_format)
ws2.write_number('C3', 0.065, percent_format)
ws2.write('A4', 'Term (Years)', text_format)
ws2.write_number('B4', 3, input_format)
ws2.write_number('C4', 6, input_format)

ws2.write('A6', 'Outputs', header_format)
ws2.write('A7', 'Monthly PMT', text_format)
ws2.write_formula('B7', '=PMT(B3/12, B4*12, -B2)', res_currency_format)
ws2.write_formula('C7', '=PMT(C3/12, C4*12, -C2)', res_currency_format)

ws2.write('A8', 'Total Paid', text_format)
ws2.write_formula('B8', '=B7*B4*12', res_currency_format)
ws2.write_formula('C8', '=C7*C4*12', res_currency_format)

ws2.write('A9', 'Total Interest Paid', text_format)
ws2.write_formula('B9', '=B8-B2', res_currency_format)
ws2.write_formula('C9', '=C8-C2', res_currency_format)

chart2 = workbook.add_chart({'type': 'column', 'subtype': 'stacked'})
chart2.add_series({
    'name': 'Principal',
    'categories': ['2. Car Loan Trap', 0, 1, 0, 2], # Option A, Option B
    'values': ['2. Car Loan Trap', 1, 1, 1, 2], # Car Price
    'fill': {'color': '#3b82f6'}
})
chart2.add_series({
    'name': 'Interest',
    'categories': ['2. Car Loan Trap', 0, 1, 0, 2],
    'values': ['2. Car Loan Trap', 8, 1, 8, 2], # Total Interest
    'fill': {'color': '#ef4444'}
})
chart2.set_title({'name': 'Total Cost Breakdown'})
chart2.set_y_axis({'name': 'Value ($)'})
ws2.insert_chart('A11', chart2, {'x_scale': 1.5, 'y_scale': 1.2})

# --- Sheet 3: Millionaire Blueprint ---
ws3 = workbook.add_worksheet('3. Millionaire Blueprint')
ws3.set_column('A:B', 25)
ws3.write('A1', 'Inputs', header_format)
ws3.write('B1', 'Values', header_format)
ws3.write('A2', 'Target Amount ($)', text_format)
ws3.write_number('B2', 1000000, currency_format)
ws3.write('A3', 'Expected Annual Return (%)', text_format)
ws3.write_number('B3', 0.09, percent_format)
ws3.write('A4', 'Target Retirement Age', text_format)
ws3.write_number('B4', 60, input_format)

ws3.write('A6', 'Scenarios (Outputs)', header_format)
ws3.write('B6', 'Required Annual Savings', header_format)
ws3.write('A7', 'Start at Age 20', text_format)
ws3.write_formula('B7', '=PMT(B3, B4-20, 0, -B2)', res_currency_format)
ws3.write('A8', 'Start at Age 30', text_format)
ws3.write_formula('B8', '=PMT(B3, B4-30, 0, -B2)', res_currency_format)

chart3 = workbook.add_chart({'type': 'column'})
chart3.add_series({
    'name': 'Required Annual Savings',
    'categories': ['3. Millionaire Blueprint', 6, 0, 7, 0],
    'values': ['3. Millionaire Blueprint', 6, 1, 7, 1],
    'points': [
        {'fill': {'color': '#10b981'}},
        {'fill': {'color': '#ef4444'}},
    ]
})
chart3.set_title({'name': 'Cost of Waiting'})
chart3.set_y_axis({'name': 'Annual Savings ($)'})
chart3.set_legend({'none': True})
ws3.insert_chart('A10', chart3, {'x_scale': 1.2, 'y_scale': 1.2})

workbook.close()
