"""
SVG Forensic Lab — image-first version
Input: path to SVG image file (/mnt/data/*.svg)
Output: full forensic report dict + markdown
"""
import re, pathlib, json
from collections import Counter, defaultdict
import xml.etree.ElementTree as ET

THREATS = {
    "script_tag": (re.compile(r"<\s*script", re.I), "critical", "Active script tag"),
    "event_handler": (re.compile(r"\bon[a-z]+\s*=", re.I), "high", "Event handler attribute"),
    "javascript_uri": (re.compile(r"javascript\s*:", re.I), "high", "javascript: URI"),
    "foreignObject": (re.compile(r"<\s*foreignObject", re.I), "high", "foreignObject - can embed HTML/JS"),
    "iframe_object": (re.compile(r"<\s*(iframe|object|embed)", re.I), "high", "iframe/object/embed"),
    "external_href": (re.compile(r"""(?:xlink:href|href)\s*=\s*["']\s*https?://""", re.I), "medium", "External http href"),
    "protocol_relative": (re.compile(r"""(?:xlink:href|href)\s*=\s*["']\s*//""", re.I), "medium", "Protocol-relative external href"),
    "data_html_js": (re.compile(r"data:\s*(?:text/html|application/(?:xhtml|javascript)|text/javascript)", re.I), "high", "Dangerous data URI"),
    "data_svg_nested": (re.compile(r"data:image/svg\+xml", re.I), "medium", "Nested SVG data URI"),
    "entity_doctype": (re.compile(r"<!DOCTYPE[^>]*<!ENTITY", re.I | re.S), "critical", "DTD entity definition"),
}

CONCEAL = {
    "display_none": re.compile(r"display\s*:\s*none|display\s*=\s*['\"]none['\"]", re.I),
    "visibility_hidden": re.compile(r"visibility\s*:\s*hidden", re.I),
    "opacity_0": re.compile(r'opacity\s*[:=]\s*["\']?0(?:\.0+)?["\']?', re.I),
    "zero_size": re.compile(r'(width|height)\s*=\s*["\']0["\']', re.I),
    "encoded_entity": re.compile(r"&#x?[0-9a-f]+;", re.I),
}

def acquire_svg_image(image_path: str):
    p = pathlib.Path(image_path)
    if not p.exists():
        raise FileNotFoundError(image_path)
    # SVG image files are text, read as utf-8
    raw = p.read_bytes()
    size = len(raw)
    try:
        text = raw.decode('utf-8')
        encoding = 'utf-8'
    except:
        try:
            text = raw.decode('utf-8-sig')
            encoding = 'utf-8-sig'
        except:
            text = raw.decode('latin-1')
            encoding = 'latin-1'
    
    is_svg = p.suffix.lower() == '.svg' or '<svg' in text[:2000].lower()
    return {
        "path": str(p),
        "filename": p.name,
        "raw_bytes": raw,
        "raw_text": text,
        "size": size,
        "encoding": encoding,
        "is_svg": is_svg,
        "lines": text.splitlines()
    }

def dissect(acquired):
    text = acquired['raw_text']
    lines = acquired['lines']
    result = {"element_counts": {}, "root_attrs": {}, "viewBox": None, "depth": 0, "namespaces": []}
    try:
        # Use ET with recovery for namespaces
        root = ET.fromstring(acquired['raw_bytes'])
        def get_tag(t):
            return t.split('}')[-1] if '}' in t else t
        tags = [get_tag(el.tag) for el in root.iter()]
        result["element_counts"] = dict(Counter(tags))
        result["root_attrs"] = dict(root.attrib)
        result["viewBox"] = root.attrib.get('viewBox')
        # depth calc
        def depth(el, d=0):
            return max([d] + [depth(c, d+1) for c in el])
        result["depth"] = depth(root)
        # namespaces from raw
        ns = re.findall(r'xmlns(?::\w+)?\s*=\s*["\']([^"\']+)["\']', text)
        result["namespaces"] = list(set(ns))
        result["parse_ok"] = True
    except Exception as e:
        result["parse_ok"] = False
        result["parse_error"] = str(e)
        # fallback counts via regex
        tags = re.findall(r"<\s*([a-zA-Z]+)", text)
        result["element_counts"] = dict(Counter([t.lower() for t in tags]))
    return result

def surface_threats(acquired):
    findings = []
    for idx, line in enumerate(acquired['lines'], 1):
        for name, (pat, risk, desc) in THREATS.items():
            if pat.search(line):
                findings.append({
                    "vector": name,
                    "risk": risk,
                    "desc": desc,
                    "line": idx,
                    "snippet": line.strip()[:250]
                })
    # Group by vector
    grouped = defaultdict(list)
    for f in findings:
        grouped[f['vector']].append(f)
    return findings, grouped

def deobfuscate(acquired):
    findings = []
    for idx, line in enumerate(acquired['lines'], 1):
        for name, pat in CONCEAL.items():
            if pat.search(line):
                findings.append({"type": name, "line": idx, "snippet": line.strip()[:200]})
    # off-canvas check
    for idx, line in enumerate(acquired['lines'], 1):
        m = re.search(r'x\s*=\s*["\'](-?\d+)["\']', line)
        if m and abs(int(m.group(1))) > 3000:
            findings.append({"type": "off_canvas_x", "line": idx, "snippet": line.strip()[:200]})
    return findings

def provenance(acquired):
    text = acquired['raw_text']
    prov = {
        "has_xml_prolog": text.lstrip().startswith('<?xml'),
        "has_doctype": '<!DOCTYPE' in text,
        "comments": re.findall(r"<!--(.*?)-->", text, re.S)[:5],
        "title": None,
        "desc": None,
        "metadata": None,
        "tool_hints": []
    }
    for tool in ["Adobe Illustrator", "Inkscape", "Figma", "Sketch", "Excalidraw", "draw.io", "Illustrator", "Canva"]:
        if tool.lower() in text.lower():
            prov["tool_hints"].append(tool)
    m = re.search(r"<title[^>]*>(.*?)</title>", text, re.S | re.I)
    if m: prov["title"] = m.group(1).strip()[:200]
    m = re.search(r"<desc[^>]*>(.*?)</desc>", text, re.S | re.I)
    if m: prov["desc"] = m.group(1).strip()[:300]
    # domains
    domains = re.findall(r"https?://([^/\"'>\s]+)", text)
    prov["domains"] = dict(Counter(domains))
    return prov

def complexity(acquired, dissected):
    text = acquired['raw_text']
    d_lengths = sum(len(m) for m in re.findall(r'd\s*=\s*["\']([^"\']+)["\']', text))
    metrics = {
        "file_size_kb": round(acquired['size']/1024,2),
        "node_count": sum(dissected['element_counts'].values()),
        "unique_tags": len(dissected['element_counts']),
        "path_data_len": d_lengths,
        "filter_count": dissected['element_counts'].get('filter',0) + len(re.findall(r"<fe\w+", text)),
        "anim_count": sum(dissected['element_counts'].get(k,0) for k in ['animate','animateTransform','animateMotion','set']),
        "depth": dissected.get('depth',0)
    }
    risk = "low"
    if metrics["file_size_kb"] > 500 or metrics["node_count"] > 1000 or metrics["depth"] > 25 or metrics["filter_count"] > 6:
        risk = "high"
    elif metrics["file_size_kb"] > 100 or metrics["node_count"] > 200:
        risk = "medium"
    metrics["render_risk"] = risk
    return metrics

def verdict(threats_grouped, conceal, complexity_metrics):
    critical = any(v[0][1]=='critical' for v in THREATS.values() if v[0] in [k for k in threats_grouped]) # simplified
    has_critical = any(f['risk']=='critical' for f in [item for sub in threats_grouped.values() for item in sub]) if threats_grouped else False
    has_high = any(f['risk']=='high' for f in [item for sub in threats_grouped.values() for item in sub]) if threats_grouped else False
    
    if has_critical:
        return "MALICIOUS", 9, "NO - SANITIZE FIRST"
    if has_high:
        return "SUSPICIOUS", 7, "SANDBOXED"
    if threats_grouped:
        return "SUSPICIOUS", 4, "SANDBOXED"
    if conceal:
        return "SUSPICIOUS", 3, "SANDBOXED"
    if complexity_metrics['render_risk']=='high':
        return "BENIGN", 2, "SANDBOXED"
    return "BENIGN", 0, "YES"

def full_forensic(image_path):
    acq = acquire_svg_image(image_path)
    if not acq['is_svg']:
        return {"error": "Not an SVG image, provide .svg file", "acquired": acq}
    dis = dissect(acq)
    threats, grouped = surface_threats(acq)
    conceal = deobfuscate(acq)
    prov = provenance(acq)
    comp = complexity(acq, dis)
    v, sev, safe = verdict(grouped, conceal, comp)
    return {
        "acquired": acq,
        "dissected": dis,
        "threats": threats,
        "threats_grouped": grouped,
        "concealment": conceal,
        "provenance": prov,
        "complexity": comp,
        "verdict": v,
        "severity": sev,
        "safe_to_render": safe
    }
