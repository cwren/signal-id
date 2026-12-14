import argparse
import csv
from pathlib import Path
from pysignalclirestapi import SignalCliRestApi 
from util import Directory

parser = argparse.ArgumentParser()
parser.add_argument('--url', default="http://localhost:8080")
parser.add_argument('--phone', required=True)
parser.add_argument('--show-safety', action="store_true")
parser.add_argument('--all-recipients', action='store_true')
parser.add_argument('--include-unknowns', action='store_true')
parser.add_argument('--group', default=None)
parser.add_argument('--csv', type=Path, default=None)
parser.add_argument('--nickname', action='store_true')

args = parser.parse_args()

def main():
    signal = SignalCliRestApi(args.url, args.phone)
    directory = Directory(signal, all_recipients=args.all_recipients, prefer_nickname=args.nickname)
    group = directory.groups_by_id.get(args.group)
    result = []
    for contact in directory.contacts:
        if not group or directory.in_group(contact, group):
            if args.csv:
                if args.include_unknowns or contact['safety_number'] != 'Unknown':
                    result.append([ 
                        contact['display_name'],
                        contact['safety_number'],
                        contact['uuid'],
                    ])
            else:
                record = f'{contact['display_name']} / address: {contact['address']}'
                if args.show_safety:
                    record += f'\n\tsafety_number: {contact['safety_number']}'
                print(record)

    if args.csv:
        with open(args.csv, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Signal Handle', 'Safety Number', 'UUID'])
            writer.writerows(result)

if __name__ == "__main__":
    main()

