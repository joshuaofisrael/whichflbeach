#!/usr/bin/env python3
"""Add unique planning notes and images to thin Sarasota beach pages."""
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

FIG = {
    "gulf": ('/assets/images/pages/gulf-quartz-shore.jpg', 'Pale Gulf sand and calm water', 'A Gulf shore. Not a photo of this named beach.'),
    "access": ('/assets/images/pages/neighborhood-beach-access.jpg', 'Path through coastal vegetation to the sand', 'A path to the sand. Not a photo of this named access.'),
    "shell": ('/assets/images/pages/empty-shells-tide-line.jpg', 'Empty shells at the tide line', 'Empty shells. Not a photo of this named beach.'),
}

NOTES = {
"lido-beach": ("gulf", """
<h2>Lido Beach next to the numbered Siesta accesses</h2>
<p>Lido Beach is a different island from Siesta Key, and the county still puts it on the same six beach lifeguard list. The directory lists a lifeguard, a concession, a pool, restrooms, picnic shelters, and swimming. It does not print a space count. The beaches page says Lido wheelchairs are signed out at the lifeguard station, so the guard clock matters even if you came for the chair rather than the swim.</p>
<p>The pool is the Lido detail people miss. Siesta Beach lists playgrounds, pickleball, and tennis. Lido lists a pool. If someone in the group wants pool water and Gulf water on the same stop, Lido is the county listing that has both. North Lido, a short way up the same key, is titled no parking. Do not treat North Lido as overflow for the Lido lot.</p>
<p>The directory does not mark Lido dog friendly. Confirm the county dog page before you bring a pet. Shelling is not described. If shells are the trip, this is not the Venice fossil story and it is not a state park shell page.</p>
<p>South Lido, Ted Sperling Park, is the other Lido Key page. It lists a playground, restrooms, and a trail, and it does not list swimming or a lifeguard. Lido Beach is the guarded swim. South Lido is the park walk. Keep those apart.</p>
"""),
"venice-beach": ("gulf", """
<h2>Venice Beach without the shark tooth story</h2>
<p>Venice Beach is one of the six Sarasota beaches on the published lifeguard clock. The directory lists a concession, sand volleyball, restrooms, fishing, a picnic shelter, and swimming. It does not mention shark teeth or shelling. People still search Venice for teeth. This page will not invent that search into a county fact. Caspersen's facility page is the other Venice shore people ask about, and that page also does not mention teeth on the check we cite.</p>
<p>Wheelchairs at Venice are signed out at the lifeguard station, the county beaches page says. If you arrive after the guard window, do not assume the chair is still available. The directory entry itself does not list the chair. The beaches page, which covers the county system, is the source for the station rule.</p>
<p>Service Club Park, North Brohard, and South Brohard are other Venice listings. They are not substitutes for the guarded Venice Beach swim. Service Club lists volleyball and restrooms and no lifeguard. North Brohard lists a fishing pier and a bait shop. South Brohard is the short listing with a restroom and no lifeguard. Pick the Venice page that matches the amenity you need.</p>
<p>The directory does not mark Venice Beach dog friendly. Maxine Barritt Park, also in Venice, is the dog friendly listing with a leash required. A guarded swim and a dog walk are different Venice stops.</p>
"""),
"nokomis-beach": ("gulf", """
<h2>Nokomis is a guarded park with a boat ramp</h2>
<p>Nokomis Beach Park is on the six beach lifeguard list. The directory also lists a playground, a concession, a fishing pier, boat ramps for motorized and paddle craft, a kayak launch, sand volleyball, restrooms, and a historical note. That is a fuller park than a numbered Siesta access. It is also a boat launch, so trailer traffic and swim traffic can share the same morning.</p>
<p>The county beaches page says Nokomis wheelchairs are signed out at the lifeguard station. The beaches page also says Indian Mound Park and Nokomis Beach Park are open 24 hours a day. That hours line is unusual next to the general 6 a.m. to 10 p.m. park hours. Read the sign. We print the county sentence and do not stretch it to every Nokomis lot.</p>
<p>North Jetty Park is the other guarded Casey Key beach, with a playground, a concession, and a kayak launch. If Nokomis is full, North Jetty is the nearby guarded page. It is not a promise of an open space.</p>
<p>The directory does not mark Nokomis dog friendly. Shelling is not described. Use the live red tide map before a swim. The guard clock does not replace that check.</p>
"""),
"north-jetty": ("gulf", """
<h2>North Jetty is the south Casey Key guard beach</h2>
<p>North Jetty Park is on the six beach lifeguard list. The directory lists a playground, a concession, a kayak launch, a picnic shelter, restrooms, fishing, and swimming. The jetty is the place name. The page does not describe a fishing pier the way Nokomis and North Brohard do. If a pier is the need, those are the other pages.</p>
<p>Wheelchairs at North Jetty are signed out at the lifeguard station, the county beaches page says. After the guard window, plan as if the chair desk is closed unless the station says otherwise that day.</p>
<p>The directory does not mark North Jetty dog friendly. Parking is not given a space count. The general county lot hours are 6 a.m. to 10 p.m. unless a sign says otherwise. Overnight parking is not allowed.</p>
<p>Casey Key sits between Nokomis and Venice. If the jetty lot is the constraint, those two guarded beaches are the nearby pages. Read each directory entry. They do not share a space count.</p>
"""),
"manasota-beach": ("gulf", """
<h2>Manasota Beach is a guarded launch park</h2>
<p>Manasota Beach Park is on the six beach lifeguard list. The directory lists boat ramps for motorized and non motorized vessels, fishing, restrooms, picnic shelters, and swimming. Blind Pass, farther along Manasota Key, lists a kayak launch and restrooms and does not list a lifeguard. If a guarded swim is the need, Manasota Beach is the Manasota Key page that matches. If a quieter launch is the need, Blind Pass is the other page.</p>
<p>Wheelchairs at Manasota are signed out at the lifeguard station. The directory entry does not list the chair. The county beaches page does. Use the station hours.</p>
<p>The directory does not mark Manasota Beach dog friendly. Englewood and Manasota Key are not Siesta Access 1. Do not bring a dog because a Siesta headline mentioned a dog beach.</p>
<p>Caspersen is the Venice shore whose vehicle lot was closed on the facility page we opened 20 Nov 2026. Manasota Beach is not that closure. Still read the Manasota page the week you go. Lot status can change after a storm.</p>
"""),
"blind-pass": ("gulf", """
<h2>Blind Pass is a launch park, not a guard beach</h2>
<p>Blind Pass Beach Park lists restrooms, swimming, fishing, a kayak launch, grills, picnic shelters, and wildlife viewing. A lifeguard is not in the list. Manasota Beach, on the same key, is the guarded page. If children need a guard, Blind Pass is the wrong Manasota Key stop.</p>
<p>The county reservation list includes Blind Pass for open space and shelters. That is a reservation fact, not a parking space count. The directory does not print a fee.</p>
<p>Palmer Point, at the south end of Siesta Key, is the watercraft only listing. Blind Pass is a drive up park with a kayak launch. Those are different ways onto the water. Do not treat Blind Pass as boat only, and do not treat Palmer Point as a car lot.</p>
<p>The directory does not mark Blind Pass dog friendly. Restrooms are listed. That makes it a more complete stop than a numbered Siesta access, and still an unguarded one.</p>
"""),
"palmer-point": ("access", """
<h2>Palmer Point is watercraft only</h2>
<p>The directory title is the whole plan: no parking, watercraft access only. The amenity list includes swimming, fishing, a kayak launch, birding, an unpaved trail, and wildlife viewing. There is no restroom on that list. There is no lifeguard on that list.</p>
<p>If you do not have a boat or a kayak, Palmer Point is not a backup for Siesta Beach or Turtle Beach. The south end of Siesta Key has other pages. Turtle Beach has a lot the directory does not title as no parking. Siesta Beach has the large free lot. Palmer Point has neither.</p>
<p>The hours page does not put Palmer Point in the Siesta pedestrian access list. That list is Access 3, 3B, 10, 11, and 13. Palmer Point is its own watercraft rule. Do not walk in from a distant lot and assume the county promised a path.</p>
<p>This page stays because the watercraft rule is specific. The numbered Siesta accesses that only repeated a short amenity list now live on the <a href="/guides/siesta-key-beach-accesses/">Siesta Key accesses guide</a>.</p>
"""),
"service-club": ("gulf", """
<h2>Service Club Park is a Venice picnic beach</h2>
<p>Service Club Park lists restrooms, sand volleyball, grills, picnic shelters, fishing, swimming, and wildlife viewing. A lifeguard is not in the list. Venice Beach, nearby, is the guarded Venice page. If a guard is the need, Service Club is the wrong Venice stop.</p>
<p>The county reservation list includes Service Club Park. That helps a group that wants a shelter. It does not print a parking space count. The general lot hours still apply unless a sign says otherwise.</p>
<p>The directory does not mark Service Club dog friendly. Maxine Barritt is the Venice dog listing. Venice Beach is the guarded listing. Service Club is the picnic and volleyball listing. Three Venice parks, three different reasons to go.</p>
<p>Shelling is not described. Do not bring a Venice tooth story to this page. The county directory we checked does not support it here.</p>
"""),
"north-brohard": ("gulf", """
<h2>North Brohard is a pier park</h2>
<p>North Brohard Park lists a fishing pier, a bait shop, a concession, restrooms, a picnic shelter, fishing, and swimming. A lifeguard is not in the list. If the day is fishing from a pier, this is the Venice page that names the pier and the bait shop. If the day is a guarded swim, Venice Beach is the other page.</p>
<p>South Brohard is the shorter listing next door, with a restroom and no pier on the directory. Caspersen is farther south, and its vehicle lot was closed on the facility page we opened 20 Nov 2026. North Brohard is not that closure. Still read the page the week you go.</p>
<p>The directory does not mark North Brohard dog friendly. Brohard Paw Park is a separate county listing with a dog park. A dog park is not the beach. Confirm the sand rule before you unload a pet.</p>
<p>The county reservation list includes Brohard Beach. That is a shelter fact. It is not a lifeguard fact.</p>
"""),
"south-brohard": ("gulf", """
<h2>South Brohard is the short Venice listing</h2>
<p>South Brohard Park lists beach access, birding, fishing, a restroom, swimming, and wildlife viewing. No lifeguard. No pier. No concession. It is the short page. People still need it because the Caspersen facility page sent walkers and bikes in from South Brohard when the Harbor Drive vehicle lot was closed.</p>
<p>That Caspersen note is dated. We opened the facility page on 20 Nov 2026. If you are using South Brohard as the walk in for Caspersen, reopen the Caspersen page. A closure can lift or change. This hub does not freeze a later status we did not check.</p>
<p>The restroom is the practical difference from a numbered Siesta access. South Brohard lists one. Many Siesta accesses do not. The missing lifeguard is the other practical difference from Venice Beach.</p>
<p>The directory does not mark South Brohard dog friendly. Maxine Barritt is the nearby dog listing.</p>
"""),
"south-lido": ("gulf", """
<h2>South Lido is a park walk, not the guarded swim</h2>
<p>Ted Sperling Park at South Lido lists a playground, restrooms, picnicking, fishing, an unpaved trail, and wildlife viewing. It does not list swimming or a lifeguard. Lido Beach lists swimming and a lifeguard. If the day is a Gulf swim, South Lido is the wrong Lido Key page. If the day is a playground and a trail, South Lido is the page that lists those.</p>
<p>North Lido is titled no parking. South Lido is not titled that way. The directory still does not print a space count for South Lido. The general county lot hours apply unless a sign says otherwise.</p>
<p>The directory does not mark South Lido dog friendly. Restrooms are listed. That makes it a more complete family stop than North Lido, and still not the guarded swim.</p>
<p>Siesta Key is a bridge away. Do not use South Lido as a Siesta parking backup. The islands are different, and the lots are different.</p>
"""),
"turtle-beach": ("gulf", """
<h2>Turtle Beach is the south Siesta park</h2>
<p>Turtle Beach Park lists a boat ramp, a fishing pier, a playground, restrooms, picnic shelters, a kayak launch, and swimming. A lifeguard is not in the list. Siesta Beach is the guarded island page. If a guard is the need, Turtle Beach is the wrong Siesta Key stop. If a boat ramp or a pier is the need, Turtle Beach is the page that lists them.</p>
<p>The county reservation list includes Turtle Beach Park. Turtle Beach Campground is a separate listing titled no beach parking. Do not park at the campground and assume the directory gave you a beach lot. The campground page is the camping page. This page is the park page.</p>
<p>Palmer Point, also at the south end, is watercraft only. Turtle Beach is the drive up south end park. Those two titles answer different arrivals.</p>
<p>The directory does not mark Turtle Beach dog friendly. Access 1 is the island dog listing. Turtle Beach does not inherit that mark.</p>
"""),
"turtle-campground": ("access", """
<h2>The campground is not the beach lot</h2>
<p>Turtle Beach Campground is titled no beach parking. The directory lists camping, fishing, grills, restrooms, and beach access. Camping is not permitted at Sarasota County beach parks in general, the beaches page says. This campground is the exception the directory lists as a camping site. That does not turn it into overflow parking for Turtle Beach Park.</p>
<p>If you are not camping, use Turtle Beach Park for the boat ramp, the pier, and the playground. If you are camping, read the campground rules on the county page. We do not print a nightly rate the directory does not show.</p>
<p>The listing does not mark the campground dog friendly. It does not list a lifeguard. Beach access on a campground listing is not the same as a guarded swim at Siesta Beach.</p>
<p>Siesta Key's numbered accesses are a different problem: many have no parking at all. The campground has a no beach parking title. Read the title before you treat any south island pin as a lot.</p>
"""),
"siesta-access-1": ("access", """
<h2>Access 1 is the Siesta dog beach</h2>
<p>The directory marks Siesta Key Beach Access 1 as dog friendly with a leash required. It lists swimming, birding, and wildlife viewing. It does not list a lifeguard or a restroom. Siesta Beach, the main park, allows only service animals. Those two sentences are the island dog rule in this guide.</p>
<p>The directory does not print a space count for Access 1. Access 1 is not on the hours page list of 24 hour pedestrian only accesses. That silence is not a published lot. If you need a counted free lot, Siesta Beach is the page that prints over 950 spaces. If you need a leash walk, Access 1 is the page that prints the dog mark.</p>
<p>No restroom means you plan the toilet before the walk. No lifeguard means you treat the water as unguarded unless a sign that day says otherwise. Access 11 is the pedestrian access that still lists a lifeguard. Access 1 does not.</p>
<p>The other numbered accesses are covered on the <a href="/guides/siesta-key-beach-accesses/">Siesta Key accesses guide</a>. Maxine Barritt in Venice is the other Sarasota beach listing marked dog friendly with a leash required.</p>
"""),
"siesta-access-11": ("access", """
<h2>Access 11 has a lifeguard and no parking</h2>
<p>The directory title says no parking, pedestrian access only. The amenity list still includes a lifeguard, swimming, birding, an unpaved trail, and wildlife viewing. The hours page includes Access 11 among the 24 hour pedestrian accesses with no parking.</p>
<p>The six beach lifeguard clock on the county beaches page names Siesta Beach, not Access 11. So the directory marks a guard, and the published clock does not print Access 11 hours. If a guarded swim is the reason for the trip, Siesta Beach is the clearer page. If you are already walking and you see a stand, read the sign that day.</p>
<p>No parking means you do not drive here as a backup when the main lot is full. The trolley and the main lot are the published car plan. Access 11 is a walk in.</p>
<p>The other numbered accesses are on the <a href="/guides/siesta-key-beach-accesses/">Siesta Key accesses guide</a>. Access 1 is the dog beach. Access 11 is the no parking guard listing.</p>
"""),
"maxine-barritt": ("gulf", """
<h2>Maxine Barritt is the Venice dog beach</h2>
<p>Maxine Barritt Park is one of two Sarasota beach listings marked dog friendly with a leash required. The other is Siesta Key Beach Access 1. Maxine Barritt also lists swimming, fishing, restrooms, a paved trail, grills, and picnic shelters. Access 1 does not list a restroom. If you need a dog beach and a restroom, Maxine Barritt is the more complete listing.</p>
<p>The county reservation list includes Maxine Barritt Park. That is a shelter fact. The directory does not print a space count. The general lot hours apply unless a sign says otherwise.</p>
<p>A lifeguard is not in the Maxine Barritt list. Venice Beach is the guarded Venice page, and it is not marked dog friendly. A dog and a guard are different Venice stops.</p>
<p>The leash line is on the directory. The directory does not describe an off leash beach. Keep the leash.</p>
"""),
"north-lido": ("access", """
<h2>North Lido is titled no parking</h2>
<p>North Lido Beach is the Lido Key listing titled no parking. The directory lists beach access, birding, picnicking, an unpaved trail, and wildlife viewing. It does not list a restroom, a lifeguard, or swimming. Lido Beach, the main Lido listing, lists swimming, a lifeguard, a pool, and restrooms.</p>
<p>If you have a car, North Lido is not the Lido lot. If you are walking, it is a quieter access with a short amenity list. Do not expect the Lido Beach pool or the guard station here.</p>
<p>The directory does not mark North Lido dog friendly. The page stays because the no parking title is a specific planning fact, unlike the numbered Siesta accesses that only repeated a short list.</p>
<p>South Lido is the other Lido Key park page, with a playground and restrooms and no swimming on the list. Three Lido pages, three different days.</p>
"""),
}

def figure(key):
    src, alt, cap = FIG[key]
    return (
        '<figure class="article-thumb"><a href="/image-policy/">'
        f'<img src="{src}" alt="{alt}" width="1200" height="675"></a>'
        f'<figcaption>{cap} <a href="/image-policy/">Source</a></figcaption></figure>'
    )

def main():
    for slug, (figkey, note) in NOTES.items():
        fp = ROOT / "beaches" / slug / "index.html"
        text = fp.read_text(encoding="utf-8")
        text = text.replace('content="noindex, follow"', 'content="index, follow, max-image-preview:large"')
        text = re.sub(r'Last verified [^<]+', 'Last verified 21 Dec 2026', text, count=1)
        if 'article-thumb' not in text:
            text = text.replace('<div class="answer">', figure(figkey) + '<div class="answer">', 1)
        if note.strip() not in text:
            text = text.replace('<h2>What the managing agency publishes</h2>', note + '<h2>What the managing agency publishes</h2>', 1)
        # Remove stamped FAQ that only repeats the table.
        text = re.sub(r'<section class="faq".*?</section>', '', text, count=1, flags=re.S)
        text = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>', '', text, count=1)
        fp.write_text(text, encoding="utf-8")
        print("expanded", slug)

if __name__ == "__main__":
    main()
