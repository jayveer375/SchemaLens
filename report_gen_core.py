import zipfile
import xml.etree.ElementTree as ET
import copy
import os

# XML Namespaces
NS = {
    'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
    'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
    'm': 'http://schemas.openxmlformats.org/officeDocument/2006/math',
    'v': 'urn:schemas-microsoft-com:vml',
    'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
    'w10': 'urn:schemas-microsoft-com:office:word',
    'w14': 'http://schemas.microsoft.com/office/word/2010/wordml',
}

W_URI = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'

def qn(tag):
    return f'{{{W_URI}}}{tag}'

def make_el(tag, attrs=None):
    el = ET.Element(qn(tag))
    if attrs:
        for k, v in attrs.items():
            if ':' in k:
                prefix, local = k.split(':')
                uri = NS.get(prefix, W_URI)
                el.attrib[f'{{{uri}}}{local}'] = v
            else:
                el.attrib[qn(k)] = v
    return el

def p_body(text, bold_prefix='', space_after=120, line_spacing=360, jc='both'):
    """Create a standard body paragraph with 1.5 line spacing and justified text."""
    p = make_el('p')
    pPr = make_el('pPr')
    pPr.append(make_el('spacing', {'w:after': str(space_after), 'w:line': str(line_spacing), 'w:lineRule': 'auto'}))
    if jc:
        pPr.append(make_el('jc', {'w:val': jc}))
    p.append(pPr)
    
    if bold_prefix:
        r_pre = make_el('r')
        rPr_pre = make_el('rPr')
        rPr_pre.append(make_el('b'))
        rPr_pre.append(make_el('bCs'))
        r_pre.append(rPr_pre)
        t_pre = make_el('t')
        t_pre.text = bold_prefix
        if bold_prefix.endswith(' '):
            t_pre.attrib['{http://www.w3.org/XML/1998/namespace}space'] = 'preserve'
        r_pre.append(t_pre)
        p.append(r_pre)
        
    r = make_el('r')
    t = make_el('t')
    t.text = text
    if text.startswith(' ') or text.endswith(' '):
        t.attrib['{http://www.w3.org/XML/1998/namespace}space'] = 'preserve'
    r.append(t)
    p.append(r)
    return p

def p_list_item(text, bold_prefix=''):
    """Create a bulleted/numbered list paragraph using ListParagraph style."""
    p = make_el('p')
    pPr = make_el('pPr')
    pPr.append(make_el('pStyle', {'w:val': 'ListParagraph'}))
    numPr = make_el('numPr')
    numPr.append(make_el('ilvl', {'w:val': '0'}))
    numPr.append(make_el('numId', {'w:val': '2'}))
    pPr.append(numPr)
    pPr.append(make_el('spacing', {'w:after': '60', 'w:line': '360', 'w:lineRule': 'auto'}))
    pPr.append(make_el('jc', {'w:val': 'both'}))
    p.append(pPr)
    
    if bold_prefix:
        r_pre = make_el('r')
        rPr_pre = make_el('rPr')
        rPr_pre.append(make_el('b'))
        rPr_pre.append(make_el('bCs'))
        r_pre.append(rPr_pre)
        t_pre = make_el('t')
        t_pre.text = bold_prefix
        if bold_prefix.endswith(' '):
            t_pre.attrib['{http://www.w3.org/XML/1998/namespace}space'] = 'preserve'
        r_pre.append(t_pre)
        p.append(r_pre)
        
    r = make_el('r')
    t = make_el('t')
    t.text = text
    if text.startswith(' ') or text.endswith(' '):
        t.attrib['{http://www.w3.org/XML/1998/namespace}space'] = 'preserve'
    r.append(t)
    p.append(r)
    return p

def p_code_line(text):
    """Create a single line of monospace code."""
    p = make_el('p')
    pPr = make_el('pPr')
    pPr.append(make_el('spacing', {'w:after': '30', 'w:line': '240', 'w:lineRule': 'auto'}))
    pPr.append(make_el('jc', {'w:val': 'left'}))
    p.append(pPr)
    
    r = make_el('r')
    rPr = make_el('rPr')
    rPr.append(make_el('rFonts', {'w:ascii': 'Consolas', 'w:hAnsi': 'Consolas', 'w:cs': 'Consolas'}))
    rPr.append(make_el('sz', {'w:val': '19'}))
    rPr.append(make_el('szCs', {'w:val': '19'}))
    rPr.append(make_el('color', {'w:val': '1F2937'}))
    r.append(rPr)
    
    t = make_el('t')
    t.text = text
    t.attrib['{http://www.w3.org/XML/1998/namespace}space'] = 'preserve'
    r.append(t)
    p.append(r)
    return p

def p_subheading(text, style='Heading3'):
    p = make_el('p')
    pPr = make_el('pPr')
    pPr.append(make_el('pStyle', {'w:val': style}))
    pPr.append(make_el('spacing', {'w:before': '180', 'w:after': '80'}))
    p.append(pPr)
    
    r = make_el('r')
    rPr = make_el('rPr')
    rPr.append(make_el('b'))
    rPr.append(make_el('bCs'))
    r.append(rPr)
    t = make_el('t')
    t.text = text
    r.append(t)
    p.append(r)
    return p

def set_cell_text(tc, text, bold=False):
    tcPr = tc.find(qn('tcPr'))
    p = tc.find(qn('p'))
    if p is None:
        p = make_el('p')
        tc.append(p)
    else:
        pPr = p.find(qn('pPr'))
        p.clear()
        if pPr is not None:
            p.append(pPr)
        else:
            pPr = make_el('pPr')
            pPr.append(make_el('spacing', {'w:after': '40', 'w:line': '240', 'w:lineRule': 'auto'}))
            p.append(pPr)
    r = make_el('r')
    if bold:
        rPr = make_el('rPr')
        rPr.append(make_el('b'))
        rPr.append(make_el('bCs'))
        r.append(rPr)
    t = make_el('t')
    t.text = text
    if text.startswith(' ') or text.endswith(' '):
        t.attrib['{http://www.w3.org/XML/1998/namespace}space'] = 'preserve'
    r.append(t)
    p.append(r)

def populate_table_rows(tbl, rows_data):
    """
    tbl: w:tbl XML element
    rows_data: list of tuples/lists of cell texts (excluding header)
    Clones row 1 formatting for extra rows if needed.
    """
    existing_trs = tbl.findall(qn('tr'))
    header_tr = existing_trs[0]
    template_data_tr = existing_trs[1] if len(existing_trs) > 1 else header_tr
    
    # Remove existing data rows
    for tr in existing_trs[1:]:
        tbl.remove(tr)
        
    for r_idx, row_values in enumerate(rows_data):
        new_tr = copy.deepcopy(template_data_tr)
        cells = new_tr.findall(qn('tc'))
        for c_idx, val in enumerate(row_values):
            if c_idx < len(cells):
                set_cell_text(cells[c_idx], str(val))
        tbl.append(new_tr)

print('Report generation framework loaded.')
