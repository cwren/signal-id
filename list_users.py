import argparse
from pysignalclirestapi import SignalCliRestApi 
from util import Directory

parser = argparse.ArgumentParser()
parser.add_argument('--url', default="http://localhost:8080")
parser.add_argument('--phone', required=True)
parser.add_argument('--show-safety', action="store_true")
parser.add_argument('--all-recipients', action='store_true')
parser.add_argument('--group', default=None)
args = parser.parse_args()

def main():
    signal = SignalCliRestApi(args.url, args.phone)
    directory = Directory(signal, args.all_recipients)
    group = directory.groups_by_id.get(args.group)
    for contact in directory.contacts:
        if not group or directory.in_group(contact, group):
            record = f'{contact['display_name']} / address: {contact['address']}'
            if args.show_safety:
                record += f'\n\tsafety_number: {contact['safety_number']}'
            
            print(record)

if __name__ == "__main__":
    main()

