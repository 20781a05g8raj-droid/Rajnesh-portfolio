import urllib.request, re

urls = [
    'https://iway-shoppe.vercel.app/',
    'https://www.oryizon.com/',
    'https://real-estate-three-roan.vercel.app/',
    'https://resturant-w1id.vercel.app/',
    'https://satish-bay.vercel.app/',
    'https://shop-seven-sage.vercel.app/'
]

for u in urls:
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
        html = urllib.request.urlopen(req, timeout=10).read().decode('utf-8', errors='ignore')
        
        # Look for og:image
        match = re.search(r'<meta[^>]*property=[\"\'\s]*og:image[\"\'\s]*[^>]*content=[\"\'\s]*([^\"\'\s>]+)[\"\'\s]*[^>]*>', html, re.I)
        if not match:
            match = re.search(r'<meta[^>]*content=[\"\'\s]*([^\"\'\s>]+)[\"\'\s]*[^>]*property=[\"\'\s]*og:image[\"\'\s]*[^>]*>', html, re.I)
            
        if match:
            print(f'{u} -> {match.group(1)}')
        else:
            print(f'{u} -> NO OG IMAGE')
    except Exception as e:
        print(f'{u} -> ERROR: {e}')
