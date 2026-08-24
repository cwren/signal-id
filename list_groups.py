import argparse
from pysignalclirestapi import SignalCliRestApi 
from util import Directory

parser = argparse.ArgumentParser()
parser.add_argument('--url', default="http://localhost:8080")
parser.add_argument('--phone', required=True)
args = parser.parse_args()

def main():
    signal = SignalCliRestApi(args.url, args.phone)
    directory = Directory(signal)
    for group in directory.groups:
        print(f'\tID: {group['internal_id']}, name: {group['name']}')

if __name__ == "__main__":
    main()

