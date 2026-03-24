import zipfile
import xml.etree.ElementTree as ET

with open('links.txt', 'w') as f:
    try:
        with zipfile.ZipFile('ASHISH RAICV.docx') as z:
            rels = z.read('word/_rels/document.xml.rels').decode('utf-8')
            root = ET.fromstring(rels)
            for child in root:
                if 'Target' in child.attrib and child.attrib.get('TargetMode') == 'External':
                    f.write(f"{child.attrib['Id']} {child.attrib['Target']}\n")
    except Exception as e:
        f.write("Error: " + str(e))
