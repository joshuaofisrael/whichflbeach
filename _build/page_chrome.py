"""Shared chrome for additive pages. Does not rewrite analytics, consent, or the beacon."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = (ROOT / "about" / "index.html").read_text(encoding="utf-8")
HEAD_END = TEMPLATE.index("</head>")
# Keep the exact launch scripts from the current about page.
TAIL = TEMPLATE[TEMPLATE.index('<script src="/assets/site.js'):]
HEADER = TEMPLATE[TEMPLATE.index("<body>"):TEMPLATE.index("<main")]
FOOTER = TEMPLATE[TEMPLATE.index("<footer"):TEMPLATE.index('<script src="/assets/site.js')]


def figure(src, alt, caption):
    return (
        '<figure class="article-thumb"><a href="/image-policy/">'
        '<img src="%s" alt="%s" width="1200" height="675"></a>'
        '<figcaption>%s <a href="/image-policy/">Source</a></figcaption></figure>'
        % (src, alt, caption)
    )


def faq_block(pairs):
    items = "".join(
        "<details><summary>%s</summary><p>%s</p></details>" % (q, a) for q, a in pairs
    )
    return (
        '<section class="faq" aria-labelledby="faq-h">'
        '<h2 id="faq-h">Questions people ask</h2>%s</section>' % items
    )


def faq_ld(pairs):
    import json
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in pairs
        ],
    }
    return '<script type="application/ld+json">%s</script>' % json.dumps(data, ensure_ascii=False)


def write_page(path, title, desc, h1, body, crumbs, faqs=None, published="2026-12-21"):
    canon = "https://whichflbeach.com" + path
    crumb_html = '<nav class="crumbs" aria-label="Breadcrumb"><ol>'
    ld_items = []
    for i, (href, name) in enumerate(crumbs):
        if i < len(crumbs) - 1:
            crumb_html += '<li><a href="%s">%s</a></li>' % (href, name)
        else:
            crumb_html += '<li aria-current="page">%s</li>' % name
        ld_items.append(
            '{"@type": "ListItem", "position": %d, "name": %s, "item": "https://whichflbeach.com%s"}'
            % (i + 1, json_str(name), href if href != path else path)
        )
    crumb_html += "</ol></nav>"
    crumbs_ld = (
        '<script type="application/ld+json">{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [%s]}</script>'
        % ",".join(ld_items)
    )
    article_ld = (
        '<script type="application/ld+json">{"@context": "https://schema.org", "@type": "Article", "headline": %s, '
        '"datePublished": "%s", "dateModified": "%s", "author": {"@type": "Organization", "name": "Which FL Beach", "url": "https://whichflbeach.com/"}, '
        '"publisher": {"@type": "Organization", "name": "Which FL Beach", "url": "https://whichflbeach.com/", "logo": {"@type": "ImageObject", "url": "https://whichflbeach.com/logo.png"}}, '
        '"image": "https://whichflbeach.com/og.png", "mainEntityOfPage": "%s"}</script>'
        % (json_str(h1), published, published, canon)
    )
    extra_ld = faq_ld(faqs) if faqs else ""
    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon}">
<meta name="robots" content="index, follow, max-image-preview:large">

<meta property="og:type" content="article"><meta property="og:site_name" content="Which FL Beach"><meta property="og:locale" content="en_US"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{canon}"><meta property="og:image" content="https://whichflbeach.com/og.png"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="https://whichflbeach.com/og.png">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/style.css?v=3">{crumbs_ld}{article_ld}{extra_ld}
</head>{HEADER}<main id="main" class="wrap">{crumb_html}<article class="prose">{body}</article></main>
{FOOTER}{TAIL}"""
    out = ROOT / path.lstrip("/")
    if path.endswith("/"):
        out = out / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out


def json_str(s):
    import json
    return json.dumps(s, ensure_ascii=False)
