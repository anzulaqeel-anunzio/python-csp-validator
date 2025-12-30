# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import argparse
import sys
import os

# Add current dir to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from validator.core import CspValidator

def main():
    parser = argparse.ArgumentParser(description="Simple CSP Validator")
    parser.add_argument("csp", help="The Content Security Policy string to validate")
    
    args = parser.parse_args()
    
    issues = CspValidator.validate(args.csp)
    
    if not issues:
        print("CSP looks reasonably secure (no obvious 'unsafe' flags).")
        sys.exit(0)
        
    print(f"Found {len(issues)} potential security risks:\n")
    for issue in issues:
        print(f" - {issue}")
        
    sys.exit(1)

if __name__ == "__main__":
    main()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
