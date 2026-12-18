import argparse
import base64
import csv
from io import BytesIO
from PIL import Image
from pathlib import Path
import requests


parser = argparse.ArgumentParser()
parser.add_argument('--url', default="http://localhost:8080")
parser.add_argument('--phone', required=True)
parser.add_argument('--contacts', type=Path, default="contacts.csv")
parser.add_argument('--output', type=Path, default="output.csv")

args = parser.parse_args()

baseUrl = args.url
account = args.phone

with open(args.contacts, 'r') as new_file:
    reader = csv.DictReader(new_file)
    fields = reader.fieldnames
    contacts = list(reader)

output = []
for contact in contacts:
    uuid = contact['UUID']
    resp = requests.get(f"{baseUrl}/v1/contacts/{account}/{uuid}/avatar")
    if resp.ok:
        try:
            img = Image.open(BytesIO(resp.content))
            img.thumbnail((40, 40), Image.Resampling.LANCZOS)

            buffer = BytesIO()
            img.save(buffer, format="PNG", optimize=True)
            png_bytes = buffer.getvalue()

            b64_encoded = base64.b64encode(png_bytes).decode("utf-8")
            contact['avatar'] = f"data:image/png;base64,{b64_encoded}"
            print(f'success: {uuid}')
        except:
            print(f'  ERROR: {uuid}')
            contact['avatar'] = ""
    else:
        print(f'missing: {uuid}')
        contact['avatar'] = ""

    output.append({
        'UUID': contact['UUID'],
        'avatar': contact['avatar'],
    })

with open(args.output, 'w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, quoting=csv.QUOTE_ALL, fieldnames=['UUID', 'avatar'])
    writer.writeheader()
    writer.writerows(output)