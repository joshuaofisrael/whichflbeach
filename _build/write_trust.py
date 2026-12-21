#!/usr/bin/env python3
"""Write expanded trust pages. Legal LLC lines stay only on legal pages."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from page_chrome import figure, write_page, ROOT

ABOUT_FIG = figure(
    "/assets/images/pages/gulf-quartz-shore.jpg",
    "Pale sand and calm Gulf water along a quiet shoreline",
    "A quiet Gulf shore. This is not a photograph of a named park.",
)
CONTACT_FIG = figure(
    "/assets/images/pages/atlantic-dune-walkover.jpg",
    "A wooden dune walkover leading to an Atlantic beach",
    "A dune walkover on an Atlantic shore. This is not a photograph of a named park.",
)
EDIT_FIG = figure(
    "/assets/images/pages/empty-shells-tide-line.jpg",
    "Empty shells on wet sand at the tide line",
    "Empty shells at the tide line. This is not a photograph of a named beach.",
)
PRIV_FIG = figure(
    "/assets/images/pages/keys-shallow-shore.jpg",
    "Clear shallow water along a Florida Keys shoreline",
    "Clear shallow water. This is not a photograph of a named Keys beach.",
)

ABOUT = f"""<h1>About Which FL Beach</h1>
<p class="byline">By Which FL Beach · Last verified 21 Dec 2026</p>
{ABOUT_FIG}
<p>Which FL Beach is an independent guide for people who need to pick a Florida beach for a real constraint. The usual constraints are parking, a dog, a lifeguard, a beach wheelchair or mat, shells, or a quiet stretch that is not the famous pavilion. We write the practical page. The managing agency still runs the beach.</p>
<h2>Who the site is for</h2>
<p>The reader we have in mind is planning a day, not collecting rankings. Maybe the lot has to be free. Maybe a child needs a guarded swim. Maybe the dog cannot stay in the car. Maybe someone in the group uses a beach wheelchair. Those questions have different answers on Siesta Key, at Fort De Soto, and on a boat only island like Cayo Costa. A single "best beach" list hides that.</p>
<p>The site is also for people who already know the beach name and need the rule. Siesta Beach allows only service animals. Access 1 on the same island is the directory listing marked dog friendly with a leash. If you only read a travel headline, you can bring the dog to the wrong sand.</p>
<p>We are not a booking site. We do not sell parking, ferry tickets, or chair rentals. We do not speak for a county, a city, Florida State Parks, FWC, or the Florida Department of Health.</p>
<h2>What we cover</h2>
<p>The guide covers beaches on the Gulf Coast, the Atlantic coast, the Panhandle, and the Keys. Each beach page is tied to a county, city, or Florida State Parks page. Sarasota County is covered in more detail because the county directory splits Siesta Key into a main park and numbered accesses that do not share the same parking or dog rule.</p>
<p>We add a beach when we can cite a managing agency page. We leave a beach off when the only source is a reputation, a review site, or a memory of a visit. Caspersen Beach is the example we use for shelling. People ask about fossil teeth there. The county facility page we checked does not mention shells or teeth, so Caspersen is not on the shelling list.</p>
<h2>How the research works</h2>
<p>We open the managing agency page and write down what it actually says. Parking fees go on the page only when the agency prints a price. Hours go on the page only when the agency prints a clock. If the page is silent, our table says so. We do not fill a blank from a third party listing.</p>
<p>When two official pages disagree, we print both lines. Siesta Beach is the current example. The county beaches directory says the access mat is 504 feet and that lifeguards work until 4:45 p.m. The Siesta Beach destination page says 454 feet and 5 p.m. Both are county pages. We do not pick a winner. The sign at the beach is the one that counts that day.</p>
<p>Live conditions stay off this site. Red tide cell counts belong on FWC. Bacteria results belong on the Florida Department of Health. Beach flag colors change with the surf. We explain how to read those sources. We do not freeze this week's number on a page that will still be online next month.</p>
<p>The longer method note is on <a href="/methodology/">sources and methods</a>. The rules for corrections, sources, and independence are on the <a href="/editorial-policy/">editorial policy</a>.</p>
<h2>Update policy</h2>
<p>Each beach page carries a last verified date. That date is the day we opened the agency page, not the day the agency last edited it. A county hours page can carry an older "updated" stamp and still be the page we opened.</p>
<p>We recheck a page when a reader sends a correction with an agency link, when we notice two official pages disagree, or when we add a new guide that depends on that fact. We do not change a last verified date just to look fresh. If we only add a cross link, the fact check date stays put.</p>
<p>Temporary closures are the hard case. Caspersen's vehicle lot was closed on the county facility page we opened on 20 Nov 2026. We wrote that as a dated observation. We do not pretend a later visit happened if we did not reopen the page.</p>
<h2>What we will not publish</h2>
<p>We do not invent a fee, a fill time, or a lifeguard hour. We do not post medical advice about red tide or heat. Agency warnings are quoted as agency warnings. We do not rank beaches as safe. A lifeguard on duty is a staffing fact, not a safety guarantee.</p>
<p>We do not take payment from a park to change a fact. Advertising, if it appears later, stays separate from the guides. The <a href="/ad-disclosure/">advertising disclosure</a> covers that.</p>
<h2>Images</h2>
<p>Guide and hub pages use photographs hosted on this site. Each image has alt text, a caption, and a small Source link to the <a href="/image-policy/">image policy</a>. The images are not presented as documentary photos of a named park. We do not copy park photography or agency logos.</p>
<h2>How to use the site</h2>
<p>Start with the <a href="/">homepage picker</a> if you know the constraint. Open a <a href="/regions/">region</a> if you know the coast. Open a county if you know the town. Then open the beach page and the agency link. The <a href="/guides/how-to-pick-a-florida-beach/">how to pick guide</a> walks through that order.</p>
<p>If a fact looks stale, <a href="/contact/">write to us</a> with the page address and the agency link. We recheck before we change the page.</p>
<p>Related reading: <a href="/guides/free-parking/">free parking</a>, <a href="/guides/best-for-dogs/">dogs</a>, <a href="/guides/siesta-key-beach-accesses/">Siesta Key accesses</a>, <a href="/guides/boat-only-florida-beaches/">boat only beaches</a>, and <a href="/guides/sea-turtle-nesting-season/">sea turtle nesting season</a>.</p>
"""

EDITORIAL = f"""<h1>Editorial policy</h1>
<p class="byline">By Which FL Beach · Last verified 21 Dec 2026</p>
{EDIT_FIG}
<p>This page is the rulebook for what Which FL Beach publishes. It sits next to <a href="/methodology/">sources and methods</a>. Methods say where a fact comes from. This policy says what we will and will not do with that fact.</p>
<h2>Independence</h2>
<p>Which FL Beach is not a park agency. No county, city, or state park pays for a mention, a ranking, or a softer dog rule. Place names identify beaches. They are not endorsements.</p>
<p>If advertising appears later, an advertiser will not choose a beach fact, a fee, or a lifeguard hour. Paid links, if we ever add them, will be labeled. The current advertising note is on the <a href="/ad-disclosure/">advertising disclosure</a>.</p>
<h2>Sources we trust</h2>
<p>Beach facts come from the managing agency: a county or city parks page, or the Florida State Parks experiences and amenities page. Shell rules come from FWC. Red tide background comes from FWC. Bacteria background comes from the Florida Department of Health. Sea turtle season dates come from FWC.</p>
<p>We do not treat a review site, a booking page, or a social post as a source for a fee, a dog rule, or a lifeguard hour. Those pages can be useful as tips. They are not the rule.</p>
<h2>What we copy, and what we leave blank</h2>
<p>We copy a price only when the agency prints it. We copy a clock only when the agency prints it. We copy a dog rule in the words the page supports. If the directory does not mark a beach dog friendly, we do not call it dog friendly. Silence is not permission.</p>
<p>When two official pages disagree, we print both and say so. We do not average them. We do not pick the more convenient number.</p>
<h2>Live conditions</h2>
<p>We do not publish today's red tide count, today's bacteria result, or today's flag color. Those change faster than a static page. Each beach page links the live sources. The <a href="/guides/red-tide/">red tide guide</a> explains the maps. The <a href="/guides/beach-flag-colors/">flag guide</a> explains the colors.</p>
<h2>Health, legal, and safety notes</h2>
<p>Anything about red tide irritation, bacteria, or wildlife handling is general information from an agency page. It is not medical advice and it is not legal advice. We do not call a beach safe. A lifeguard on duty is a staffing fact.</p>
<h2>Corrections</h2>
<p>Send the page address, the sentence that looks wrong, and a link to the agency page that shows the current fact. We recheck before we edit. If the agency page still says the old thing, we leave our page alone and say so. If the agency page changed, we update the fact and the verified date.</p>
<p>We do not quietly rewrite a page to hide a mistake. If a correction changes a planning fact, the page should show the new verified date.</p>
<h2>Updates that are not fact checks</h2>
<p>A new internal link, a caption fix, or a related reading line is not a new fact check. Those edits can change the page without moving the verified date. We do not bump dates across the site to manufacture freshness.</p>
<h2>Original writing</h2>
<p>We write the summaries ourselves. We do not paste a park page into our layout. Quotes stay short and attributed. Tables hold the facts the agency published. The "who it suits" line is our planning note from those facts. It is labeled that way.</p>
<h2>Images</h2>
<p>Images on guides and hubs are hosted here. Captions carry a small Source link to the <a href="/image-policy/">image policy</a>. We do not present those images as photos of a named park. We do not use agency logos.</p>
<h2>Conflicts and complaints</h2>
<p>If you think a page is unfair to a place, send the agency link that supports your reading. We will recheck. We will not change a fact because a business wants more visitors.</p>
<p>Questions go through the <a href="/contact/">contact page</a>. Privacy questions go through the <a href="/privacy/">privacy policy</a>.</p>
"""

CONTACT = f"""<h1>Contact us</h1>
<p class="byline">By Which FL Beach · Last verified 21 Dec 2026</p>
{CONTACT_FIG}
<p>Which FL Beach is a small independent guide. The contact address is <a href="mailto:joshuaofisrael@gmail.com">joshuaofisrael@gmail.com</a>. Use it for corrections, source questions, and notes about a beach we should add. We read the mail. We do not run a park desk.</p>
<h2>Corrections</h2>
<p>A useful correction has three parts. First, the address of the page on this site. Second, the sentence or table cell that looks wrong. Third, a link to the county, city, state park, FWC, or health department page that shows the current fact.</p>
<p>If you only say "the fee changed," we still have to find the agency page. A link saves a round trip. If the agency page is silent, we will not fill the blank from a receipt or a photo of a pay station unless the managing agency also publishes that price.</p>
<p>We recheck before we change a page. If the agency page still supports the old line, we will say so. If it changed, we update the fact and the verified date.</p>
<h2>What we can answer</h2>
<p>We can explain how a page was sourced. We can point you to the agency link already on the beach page. We can say why a famous shelling beach is missing from a list: usually because the park page we checked does not mention shells.</p>
<p>We can also say when two official pages disagree. That is not a brush off. It is the fact.</p>
<h2>What we cannot do</h2>
<p>We cannot reserve a shelter, a campsite, or a ferry seat. We cannot tell you whether the Siesta lot is full this morning. We cannot post today's red tide count. We cannot speak for a lifeguard, a ranger, or a county code officer.</p>
<p>We cannot give medical advice about a sting, a red tide cough, or a cut from a shell. Use local emergency services or a clinician. Agency warning pages are linked from the guides. They are not a diagnosis.</p>
<p>We cannot change a dog rule because a visit went badly. The rule is whatever the managing agency publishes and whatever the sign says that day.</p>
<h2>Suggesting a beach</h2>
<p>If you want a beach added, send the managing agency page. A county park page or a Florida State Parks experiences page is enough to start. A list of amenities copied from a travel blog is not enough. We add a beach when we can cite the manager.</p>
<p>Numbered neighborhood accesses are a special case. If the county only publishes a short amenity list, a separate page can become a near duplicate of the next access. In that case we may cover the access on a combined guide instead of a thin page of its own. The <a href="/guides/siesta-key-beach-accesses/">Siesta Key accesses guide</a> is that kind of page.</p>
<h2>Privacy of a message</h2>
<p>If you email us, we use the message and the address to reply and to keep a record of a correction. We do not add you to a mailing list. The <a href="/privacy/">privacy policy</a> covers analytics, cookies, and advertising.</p>
<h2>Response</h2>
<p>We read every message. A correction with an agency link gets checked against that page. A booking request gets a short no, because we do not take bookings. A question about today's surf gets pointed to the flag, FWC, or the health department, because those conditions are not ours to freeze.</p>
<p>For how we research a page, read <a href="/about/">About</a> and the <a href="/editorial-policy/">editorial policy</a>.</p>
"""

PRIVACY_INNER = f"""<h1>Privacy Policy</h1>
{PRIV_FIG}
<p>Last updated 21 Dec 2026. This policy explains how Which FL Beach (whichflbeach.com), a trade name of Joshua Israel Ventures LLC, a Florida limited liability company, handles information. It is written for a reader, not as a substitute for the cookie banner. The banner and the Cookie settings link in the footer are how you change analytics consent.</p>
<h2>Who we are</h2>
<p>Which FL Beach publishes beach planning pages. We do not run user accounts. We do not ask you to create a profile. Most visits leave us with no name and no email.</p>
<h2>Analytics</h2>
<p>The public site uses Cloudflare Web Analytics and Google Analytics 4.</p>
<p>Cloudflare Web Analytics counts visits. It does not use cookies and does not track you across sites. The launch build includes that beacon on every page. The preview build does not include it.</p>
<p>Google Analytics 4 measures page visits for this site. The launch build loads the Google tag (gtag) only after you accept the cookie banner. Until then, Google Consent Mode v2 defaults are denied for ad storage, ad user data, ad personalization, and analytics storage. If you accept, analytics storage is set to granted and the tag loads for our GA4 property. Ad storage stays denied until advertising consent is collected. If you reject, the tag is not loaded. Use the Cookie settings link in the footer to change your choice. That choice is stored in local storage in your browser. The preview build does not include Google Analytics 4.</p>
<h2>Contact</h2>
<p>If you email joshuaofisrael@gmail.com, we use your message and your address to reply. We keep them only as long as we need for that reply and for a record of a correction. We do not sell contact messages. We do not add a correction sender to a marketing list.</p>
<h2>Advertising</h2>
<p>Which FL Beach uses Google AdSense account ca-pub-5681559774142917. The site includes the AdSense script and a google-adsense-account meta tag so Google can verify the property. We have not placed ad units on pages yet, so you should not see display ads today.</p>
<h2>Google advertising cookies and your choices</h2>
<p>Third-party vendors, including Google, use cookies to serve ads based on a user's prior visits to this website or other websites. Google's use of advertising cookies enables it and its partners to serve ads based on your visit to this site and/or other sites on the Internet. You may opt out of personalized advertising by visiting <a href="https://adssettings.google.com/" rel="nofollow noopener">Google Ads Settings</a>. Alternatively, you can opt out of a third-party vendor's use of cookies for personalized advertising at <a href="https://www.aboutads.info/choices/" rel="nofollow noopener">aboutads.info/choices</a>. For more information, see <a href="https://policies.google.com/technologies/partner-sites" rel="nofollow noopener">how Google uses information from sites or apps that use its services</a>.</p>
<p>When ad units go live, Google and its partners may use cookies or similar technology to serve and measure ads, including ads based on prior visits to this or other sites. You can opt out of personalized advertising at Google Ads Settings and at aboutads.info. Where the law requires it, we will ask for consent before advertising cookies are set. Our Consent Mode defaults keep ad storage denied until that consent step is added. Publisher details also appear in the site root ads.txt file.</p>
<p>An advertiser does not choose beach facts. See the <a href="/ad-disclosure/">advertising disclosure</a>.</p>
<h2>Cookies and local storage</h2>
<p>Which FL Beach itself sets no cookies. Google Analytics 4 may set cookies only after you accept. Cloudflare Web Analytics does not use cookies. When AdSense ad units are active and consent is granted, Google may set advertising cookies. The site works if your browser blocks cookies. The consent choice itself is stored in local storage so the banner does not have to ask on every page.</p>
<h2>Hosting and logs</h2>
<p>The site is hosted on GitHub Pages, which may log IP addresses for security and operations. Those logs are controlled by the host, not by a form on this site. We do not receive a copy of every visit as a named record.</p>
<h2>Links to other sites</h2>
<p>Beach pages link to county parks, Florida State Parks, FWC, and the Florida Department of Health. Those sites have their own privacy practices. Opening an agency link is a visit to that agency, not a form on Which FL Beach.</p>
<h2>Your rights</h2>
<p>You can ask us to access, correct or delete personal information we hold. Email <a href="mailto:joshuaofisrael@gmail.com">joshuaofisrael@gmail.com</a>. Residents of some states and countries may have additional rights, which we will honor. Because we do not run accounts, the personal information we are likely to hold is a correction email.</p>
<h2>Children</h2>
<p>The site is for a general audience and is not directed at children under 13. We do not knowingly collect personal information from children.</p>
<h2>Changes</h2>
<p>We will post changes here with a new date. If a change affects cookies or advertising, the cookie banner and this page should both stay consistent with the scripts on the site.</p>
<p>Related pages: <a href="/about/">About</a>, <a href="/contact/">Contact</a>, <a href="/editorial-policy/">Editorial policy</a>.</p>
<p class="legal-line">© 2026 Joshua Israel Ventures LLC. All rights reserved. Which FL Beach is a trade name of Joshua Israel Ventures LLC, a Florida limited liability company.</p>
"""


def main():
    write_page("/about/", "About Which FL Beach",
               "Who Which FL Beach is for, how beach facts are researched, and how pages are updated.",
               "About Which FL Beach", ABOUT,
               [("/", "Home"), ("/about/", "About Which FL Beach")])
    write_page("/editorial-policy/", "Editorial Policy | Which FL Beach",
               "Editorial rules for Which FL Beach: sources, corrections, independence, and what we will not publish.",
               "Editorial policy", EDITORIAL,
               [("/", "Home"), ("/editorial-policy/", "Editorial policy")])
    write_page("/contact/", "Contact Which FL Beach",
               "How to send a correction, suggest a beach, or ask how a Which FL Beach page was sourced.",
               "Contact us", CONTACT,
               [("/", "Home"), ("/contact/", "Contact")])
    # Privacy keeps the legal line and existing analytics/ad wording.
    write_page("/privacy/", "Privacy Policy | Which FL Beach",
               "Privacy Policy for Which FL Beach (whichflbeach.com).",
               "Privacy Policy", PRIVACY_INNER,
               [("/", "Home"), ("/privacy/", "Privacy Policy")])
    print("wrote trust pages")

if __name__ == "__main__":
    main()
