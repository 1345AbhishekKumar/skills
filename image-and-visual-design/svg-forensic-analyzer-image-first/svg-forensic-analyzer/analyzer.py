import xml.etree.ElementTree as ET
import re, pathlib
from collections import Counter

THREAT_PATTERNS = {
    "script_tag": re.compile(r"<script", re.I),
    "event_handler": re.compile(r"\bon\w+\s*=", re.I),
    "javascript_uri": re.compile(r"javascript:", re.I),
    "foreignObject": re.compile(r"<foreignObject", re.I),
    "external_href": re.compile(r'xlink:href="https?://|href="https?://', re.I),
    "data_uri_html_js": re.compile(r"data:text/html|data:application/javascript|data:text/javascript", re.I),
    "iframe": re.compile(r"<iframe|<object|<embed", re.I),
}

def read_svg_image(path: str) -> str:
    """Handles SVG uploaded as image — reads as text, tolerant of encoding."""
    p = pathlib.Path(path)
    # Try utf-8, utf-8-sig (BOM), then latin-1
    for enc in ["utf-8", "utf-8-sig", "latin-1"]:
        try:
            return p.read_text(encoding=enc)
        except Exception:
            continue
    # Last resort: read bytes and decode ignoring errors
    return p.read_bytes().decode('utf-8', errors='ignore')

def forensic_from_path(svg_path: str):
    svg_text = read_svg_image(svg_path)
    return forensic_from_text(svg_text, filename=svg_path)

def forensic_from_text(svg_text: str, filename="inline.svg"):
    report = {"filename": filename}
    report['size_bytes'] = len(svg_text.encode('utf-8'))
    report['lines'] = svg_text.count('\n')+1
    
    # Dissect
    try:
        root = ET.fromstring(svg_text.encode('utf-8'))
        all_tags = [el.tag.split('}')[-1] for el in root.iter()]
        report['element_counts'] = dict(Counter(all_tags))
        report['root_attrs'] = dict(root.attrib)
        report['parse_ok'] = True
    except Exception as e:
        report['parse_error'] = str(e)
        report['element_counts'] = {}
        report['parse_ok'] = False
    
    # Surface
    threats = []
    for name, pat in THREAT_PATTERNS.items():
        for i, line in enumerate(svg_text.splitlines(), 1):
            if pat.search(line):
                threats.append({"vector": name, "line": i, "snippet": line.strip()[:300]})
    report['threats'] = threats
    
    # Deobfuscate
    conceal = []
    if re.search(r'display\s*:\s*none', svg_text, re.I): conceal.append("display:none")
    if 'opacity="0"' in svg_text or 'opacity:0' in svg_text or 'opacity="0.0"' in svg_text: conceal.append("opacity 0")
    if '&#x' in svg_text or '&#' in svg_text: conceal.append("encoded entities")
    if '<!--' in svg_text and ('<' in svg_text.split('<!--')[-1].split('-->')[0] if '<!--' in svg_text else False): conceal.append("comment with tags")
    report['concealment'] = conceal
    
    # Provenance
    external_domains = re.findall(r'https?://([^/\"\'\s>]+)', svg_text)
    report['external_domains'] = dict(Counter(external_domains))
    report['has_comments'] = "<!--" in svg_text
    report['creator_hints'] = [t for t in ["Illustrator","Inkscape","Figma","Sketch","Excalidraw"] if t.lower() in svg_text.lower()]
    
    # Verdict
    if any(t['vector'] in ('script_tag','foreignObject','iframe') for t in threats):
        verdict, severity = "MALICIOUS", 9
    elif any(t['vector'] in ('javascript_uri','data_uri_html_js','event_handler') for t in threats):
        verdict, severity = "SUSPICIOUS", 7
    elif threats or conceal:
        verdict, severity = "SUSPICIOUS", 4
    else:
        verdict, severity = "BENIGN", 1
    report['verdict'] = verdict
    report['severity'] = severity
    return report

# Example usage:
# r = forensic_from_path("/mnt/data/image.svg")
# print(r)
