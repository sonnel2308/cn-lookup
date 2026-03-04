#!/usr/bin/env python3
import pprint

from lookup_dictionary import LookupDictionary


def main():
    print("Initialising...")
    lookup_dict = LookupDictionary()
    print("Complete")
    
    while True:
        try:
            inpt = input()
        except:
            print("Exiting...")
            return
        res = lookup_dict.lookup(inpt)
        
        pprint.pprint(res)

if __name__ == '__main__':
    main()
