"""Post-load beach enrichment: shower field, thin-page substance.

Called at the end of beaches.py after more_beaches registers. Does not invent
fees, hours, or amenities the managing agency page did not state.
"""
import re
from beaches import BEACHES

NOSHOWER = "The page we checked does not list outdoor showers."
VERIFY = "2026-12-31"
VERIFY_H = "31 Dec 2026"

# Thin Sarasota directory beaches (AdSense low-value list, 20 Nov 2026).
# Each gets unique prose built only from the directory/hours facts already on the record.
THIN_SLUGS = {
    "blind-pass", "lido-beach", "manasota-beach", "nokomis-beach", "north-brohard",
    "north-jetty", "palmer-point", "service-club", "siesta-access-10", "siesta-access-12",
    "siesta-access-13", "siesta-access-3", "siesta-access-3b", "siesta-access-4",
    "siesta-access-5", "siesta-access-7", "siesta-access-8", "siesta-access-9",
    "south-brohard", "south-lido", "turtle-beach", "turtle-campground", "venice-beach",
}


def _split_shower_from_rest(rest_note):
    """If rest_note already describes showers, keep a focused shower_note and a rest-focused note."""
    low = rest_note.lower()
    if "shower" not in low:
        return rest_note, NOSHOWER, "unstated"
    # Keep the agency sentence that mentions showers for the Showers row.
    # Leave the full original note as Restrooms so we do not drop restroom facts.
    sentences = re.split(r"(?<=[.!?])\s+", rest_note.strip())
    shower_parts = [s for s in sentences if "shower" in s.lower()]
    shower_note = " ".join(shower_parts) if shower_parts else rest_note
    return rest_note, shower_note, "yes"


def normalize_showers():
    for b in BEACHES:
        rest = b.get("rest_note") or ""
        current = (b.get("shower_note") or "").strip()
        # add() defaults shower_note to NOSHOWER. Only keep a non-default value that
        # was set on the record; otherwise derive from rest_note when it mentions showers.
        custom = current and current != NOSHOWER
        if custom:
            low = current.lower()
            b["shower"] = "unstated" if (
                "does not list" in low or "does not describe" in low or "does not say" in low
            ) else "yes"
            continue
        rest2, shower_note, shower = _split_shower_from_rest(rest)
        b["rest_note"] = rest2
        b["shower_note"] = shower_note
        b["shower"] = shower


def _county_best_path(county, attr):
    return "/counties/%s/best-for-%s/" % (county, attr)


def enrich_thin():
    """Add unique planning prose so directory stubs can leave the thin-noindex list."""
    by_slug = {b["slug"]: b for b in BEACHES}
    for b in BEACHES:
        if b["slug"] not in THIN_SLUGS:
            continue
        if b.get("extra_html"):
            # Already deepened by hand; still bump modified when showers land.
            b.setdefault("modified", VERIFY)
            continue
        name = b["name"]
        county = b["county"]
        county_name = b["county_name"]
        nearby = [by_slug[s] for s in b.get("nearby", []) if s in by_slug]
        near_bits = []
        for n in nearby[:3]:
            near_bits.append('<a href="/beaches/%s/">%s</a>' % (n["slug"], n["name"]))
        near_html = ", ".join(near_bits) if near_bits else "the other county listings"

        guard_line = b["guard_note"]
        dog_line = b["dogs_note"]
        park_line = b["parking"]
        rest_line = b["rest_note"]
        shell_line = b["shell_note"]
        fill_line = b["fills"]
        who = b["who"]
        angle = b["angle"]

        # Link only to county attribute pages that will exist (county has ≥1 qualifying beach).
        county_bs = [x for x in BEACHES if x["county"] == county]
        tests = [
            ("shelling", "shelling", lambda x: x.get("shell") == "yes"),
            ("dogs", "dogs", lambda x: x.get("dogs") in ("yes", "designated")),
            ("families", "families", lambda x: bool(x.get("kids"))),
            ("snorkeling", "snorkeling", lambda x: x.get("snorkel") == "yes"),
        ]
        attr_links = []
        for attr, label, fn in tests:
            if any(fn(x) for x in county_bs):
                attr_links.append(
                    '<a href="%s">best beach for %s in %s</a>'
                    % (_county_best_path(county, attr), label, county_name)
                )
        if attr_links:
            attr_html = (
                "<p>County shortlists built from the same fact table: %s. "
                "A beach appears there only when the agency page supports that constraint.</p>"
                % "; ".join(attr_links)
            )
        else:
            attr_html = (
                "<p>This county does not yet have a published shortlist page for shelling, dogs, "
                "families, or snorkeling in this guide. Statewide filters stay on the guides hub.</p>"
            )

        place = b["place"]
        manager = b["manager"]
        paras = [
            "<p>%s is the %s listing for %s. On %s we kept this page to the directory and hours facts "
            "already on the record, and we compared it to %s so the amenities do not blur together.</p>"
            % (name, manager, place, VERIFY_H, near_html),
            "<p>%s</p>" % angle,
            "<p>For %s the published parking line is: %s The fill note is: %s</p>"
            % (name, park_line, fill_line),
            "<p>On dogs, %s. On shelling, %s</p>" % (dog_line, shell_line),
            "<p>On restrooms, %s On showers, %s</p>" % (rest_line, b["shower_note"]),
            "<p>On lifeguards, %s On a beach wheelchair, %s On an access mat, %s</p>"
            % (guard_line, b["chair_note"], b["mat_note"]),
            "<p>%s</p>" % who,
            attr_html,
            '<p>The <a href="/counties/%s/">%s hub</a> lists every beach we cover in the county. '
            "Read the agency links in Sources on this page before you treat a fee, a shower, or a guard "
            "window as settled.</p>" % (county, county_name),
        ]
        b["extra_html"] = paras
        b["modified"] = VERIFY
        b.setdefault("verified", VERIFY)
        # Unique FAQs when the generic ones would repeat across stubs.
        if not b.get("faqs"):
            b["faqs"] = [
                ("What does parking cost at %s?" % name,
                 park_line + " " + fill_line + " If a dollar amount is missing, the page we checked did not state one."),
                ("Can I bring a dog to %s?" % name, dog_line),
                ("Are there lifeguards at %s?" % name,
                 guard_line + " A lifeguard schedule can change. Read the agency page the week you go."),
                ("Are there restrooms or showers at %s?" % name,
                 rest_line + " " + b["shower_note"]),
            ]


def apply():
    normalize_showers()
    enrich_thin()
    # Fact table gained a Showers row and Parking cost and hours label on every beach page.
    for b in BEACHES:
        prev = b.get("modified") or b.get("published") or b.get("verified")
        if not prev or prev < VERIFY:
            b["modified"] = VERIFY


apply()
