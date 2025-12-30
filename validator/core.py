# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

class CspValidator:
    @staticmethod
    def validate(csp_string):
        issues = []
        csp_string = csp_string.strip()
        if not csp_string:
            return ["CSP string is empty"]
            
        directives = [d.strip() for d in csp_string.split(';') if d.strip()]
        
        # Check for unsafe-inline or unsafe-eval or *
        for directive in directives:
            parts = directive.split()
            name = parts[0]
            values = parts[1:] if len(parts) > 1 else []
            
            if name == 'default-src' and '*' in values:
                issues.append("Avoid using wildcard '*' in default-src")
                
            if "'unsafe-inline'" in values:
                 issues.append(f"Directive '{name}' allows 'unsafe-inline' (XSS risk)")
                 
            if "'unsafe-eval'" in values:
                 issues.append(f"Directive '{name}' allows 'unsafe-eval' (XSS risk)")
                 
            if name == 'script-src' and '*' in values:
                  issues.append("Avoid using wildcard '*' in script-src")
            
            if name == 'object-src' and "'none'" not in values and len(values) > 0:
                 # Best practice suggests object-src 'none'
                 pass # Warning maybe?

        return issues

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
