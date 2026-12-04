"""dist/ (staging at /golden2) -> prod/ (root deploy for www.goldentrowelstucco.com)."""
import os, re, shutil, glob
ROOT = os.path.dirname(os.path.abspath(__file__)); D = f"{ROOT}/dist"; P = f"{ROOT}/prod"
shutil.rmtree(P, ignore_errors=True); shutil.copytree(D, P)
TEXT = (".html", ".css", ".js", ".xml", ".webmanifest", ".txt", ".json")
n = 0
for f in glob.glob(f"{P}/**/*", recursive=True):
    if not f.endswith(TEXT) or os.path.isdir(f): continue
    s = open(f, errors="ignore").read(); o = s
    s = s.replace('"/golden2/"', '"/"').replace("'/golden2/'", "'/'")
    s = s.replace("/golden2/", "/")
    s = re.sub(r'\s*<meta name="robots" content="noindex, nofollow">', "", s)
    if s != o: open(f, "w").write(s); n += 1
print("rewrote", n, "files")

open(f"{P}/robots.txt", "w").write("""User-agent: *
Allow: /
Disallow: /404.html

Sitemap: https://www.goldentrowelstucco.com/sitemap.xml
""")

open(f"{P}/.htaccess", "w").write(r"""# Golden Trowel Stucco — production
Options -Indexes
AddDefaultCharset UTF-8
<IfModule mod_mime.c>
  AddType video/mp4 .mp4
  AddType video/webm .webm
  AddType image/webp .webp
  AddType application/manifest+json .webmanifest
</IfModule>
ErrorDocument 404 /404.html

<IfModule mod_rewrite.c>
  RewriteEngine On
  # https + www, one hop -- only once the real domain points here (temp *.mytemp.website address is left alone)
  RewriteCond %{HTTP_HOST} goldentrowelstucco\.com$ [NC]
  RewriteCond %{HTTPS} off [OR]
  RewriteCond %{HTTP_HOST} !^www\. [NC]
  RewriteRule ^(.*)$ https://www.goldentrowelstucco.com/$1 [R=301,L]

  # never serve the build tooling
  RedirectMatch 404 ^/_tools/

  # --- redirects from the old WordPress site ---
  RewriteRule ^privacy-policy/?$ /terms/ [R=301,L]
  RewriteRule ^about/blog/(page/)?[0-9]+/?$ /about/blog/ [R=301,L]
  RewriteRule ^about/blog/(category|tag|author)/.*$ /about/blog/ [R=301,L]
  RewriteRule ^(feed|comments/feed)/?$ /about/blog/ [R=301,L]
  RewriteRule ^about/blog/.*/feed/?$ /about/blog/ [R=301,L]
  RewriteCond %{QUERY_STRING} ^p=[0-9]+ [OR]
  RewriteCond %{QUERY_STRING} ^s=
  RewriteRule ^$ /? [R=301,L]
  RewriteRule ^(wp-admin|wp-login\.php|wp-content|wp-includes|wp-json|xmlrpc\.php).*$ - [R=410,L]

  # tidy URLs
  RewriteRule ^(.*)index\.html$ /$1 [R=301,L]
  RewriteCond %{REQUEST_FILENAME} !-f
  RewriteCond %{REQUEST_FILENAME} !-d
  RewriteCond %{REQUEST_URI} !/$
  RewriteCond %{REQUEST_URI} !\.[a-zA-Z0-9]{2,5}$
  RewriteRule ^(.*)$ /$1/ [R=301,L]
</IfModule>

<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css application/javascript application/json image/svg+xml text/xml
</IfModule>
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType image/webp "access plus 1 year"
  ExpiresByType image/png "access plus 1 year"
  ExpiresByType image/jpeg "access plus 1 year"
  ExpiresByType video/mp4 "access plus 1 year"
  ExpiresByType video/webm "access plus 1 year"
  ExpiresByType text/css "access plus 1 month"
  ExpiresByType application/javascript "access plus 1 month"
  ExpiresByType text/html "access plus 0 seconds"
</IfModule>
<IfModule mod_headers.c>
  Header always set X-Content-Type-Options "nosniff"
  Header always set Referrer-Policy "strict-origin-when-cross-origin"
  Header always set Permissions-Policy "camera=(), microphone=(), geolocation=()"
  <FilesMatch "\.(webp|png|jpg|mp4|webm|css|js)$">
    Header set Cache-Control "public, max-age=31536000, immutable"
  </FilesMatch>
</IfModule>
""")
# checks
left = [f for f in glob.glob(f"{P}/**/*.html", recursive=True) if "golden2" in open(f).read() or "noindex" in open(f).read()]
print("pages still carrying staging markers:", len(left))
print("prod size MB", round(sum(os.path.getsize(f) for f in glob.glob(f"{P}/**/*.*", recursive=True)) / 1e6, 1))
