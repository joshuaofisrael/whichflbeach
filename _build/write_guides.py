#!/usr/bin/env python3
"""Write the three long guides. Run from the repo root."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from page_chrome import figure, faq_block, write_page

SIESTA_FAQ = [
    ("Which Siesta Key accesses have no parking?",
     "The county hours page names Access 3, 3B, 10, 11, and 13 as open 24 hours with no parking. The beach directory titles those same accesses as pedestrian access only."),
    ("Where can I take a dog on Siesta Key?",
     "The directory marks Siesta Key Beach Access 1 as dog friendly with a leash required. The Siesta Beach page allows only service animals on that beach."),
    ("Does Access 11 have a lifeguard if it has no parking?",
     "Yes. The directory lists a lifeguard at Access 11 and still titles that access as no parking, pedestrian only."),
    ("Is the main Siesta Beach lot free?",
     "The Siesta Beach page says there are over 950 free spaces. The hours page says that main lot is free and open year round from 6 a.m. to 10 p.m."),
]

BOAT_FAQ = [
    ("Which beaches in this guide have no car lot?",
     "Anclote Key, Caladesi Island, Egmont Key, Cayo Costa, Don Pedro Island, and Shell Island are reached by boat or ferry on the park pages we checked. Palmer Point in Sarasota is titled as watercraft access only."),
    ("Can I drive to Don Pedro and still swim?",
     "No. The park page says the Gulf beach is accessible only by private boat. The land base has parking and does not offer swimming."),
    ("Are there restrooms on Egmont Key?",
     "The Egmont Key page says there are no restroom facilities on the island."),
    ("Can I bring a dog on the Caladesi ferry?",
     "The Caladesi page says pets are not allowed on the ferry and are not allowed on the beach at any time."),
]

TURTLE_FAQ = [
    ("When is sea turtle nesting season in Florida?",
     "FWC says nesting season starts March 1 in Brevard through Broward counties and May 1 in all other counties. The season extends through October 31."),
    ("What should I do if I see a marked nest?",
     "Leave the markers in place. FWC beach cleaning rules describe a marked circle around a nest and say mechanical equipment stays out of that circle."),
    ("Why do beach towns ask people to keep lights low?",
     "FWC says lights visible from the beach can disorient nesting turtles and hatchlings. Its lighting page asks for lights that are low, long wavelength, and shielded."),
    ("Who do I call about a disturbed nest?",
     "FWC asks people to report a disturbed nest or an injured, dead, or harassed sea turtle through Wildlife Alert. The number is on the FWC sea turtle pages."),
]


def siesta_body():
    fig = figure(
        "/assets/images/pages/neighborhood-beach-access.jpg",
        "A sandy path between coastal vegetation leading toward the shore",
        "A neighborhood path to the sand. This is not a photograph of a named Siesta Key access.",
    )
    return f"""<h1>Siesta Key beach accesses: parking, dogs, and lifeguards</h1>
<p class="byline">By Which FL Beach · Last verified 21 Dec 2026</p>
{fig}
<div class="answer"><p>Siesta Beach is the staffed park with the big free lot. The numbered accesses along the same island are a different trip. Several of them have no parking at all. One of them is the dog beach. One of them still lists a lifeguard even though the title says pedestrian only.</p></div>
<p>People search for Siesta Key parking as if the island were one beach. The county pages do not treat it that way. <a href="/beaches/siesta-beach/">Siesta Beach</a> is the destination park. The numbered accesses are separate directory entries, and the <a href="https://sarasotacountyfl.qscend.com/311/knowledgebase/article/1010" rel="nofollow noopener">beach and parking hours page</a> singles out five of them for a 24 hour pedestrian rule. If you drive to the wrong access, you can end up circling a street that the county never promised would hold a car.</p>
<p>We opened the <a href="https://www.sarasotacountyparks.com/parks-and-facilities/discover-a-park/type-of-park/beaches" rel="nofollow noopener">Sarasota County beach directory</a> and the hours page again on 21 Dec 2026. The notes below follow those pages. They do not invent a space count for an access the county left blank.</p>
<h2>Start with the main park if you need a car, a guard, or a restroom</h2>
<p>The Siesta Beach destination page says the park has over 950 free parking spaces, including room for recreational vehicles, motorcycles, and accessible spaces. The hours page says that main lot is free and open year round from 6 a.m. to 10 p.m. Dry sand at county beaches is otherwise listed as 6 a.m. to 10 p.m. Overnight parking is not allowed in county beach lots.</p>
<p>The same destination page says only service animals are allowed on Siesta Beach. Beach wheelchairs are free, year round, and signed out at the main pavilion concession. The directory says the access mat extends 504 feet toward the Gulf. The destination page says 454 feet. Both are county pages. Use the sign at the beach for the day you go.</p>
<p>Lifeguard hours also split. The directory says guards are on duty 10 a.m. to 4:45 p.m., seven days a week, at six named beaches including Siesta Beach. The destination page says 10 a.m. to 5 p.m. Plan on the earlier close if you need a guarded swim. After that window, the water is unguarded even if people are still on the sand.</p>
<p>The Siesta Key Breeze trolley is free, the destination page says, and runs 8 a.m. to 10 p.m. every day, with modified hours on some holidays. That matters when the main lot is busy. It does not create parking at an access the hours page lists as pedestrian only.</p>
<h2>The five accesses the hours page names</h2>
<p>The hours page says wet sand stays open 24 hours, and that pedestrians can reach the shoreline through Siesta Beach Accesses 3, 3B, 10, 11, and 13. All of those accesses are open 24 hours and do not provide parking. The directory titles match that rule. The county lists each access with its own street label. That label is not a promise of a shoulder wide enough for a car.</p>
<p>Access 3 and Access 3B sit close together on the directory. Both are titled no parking, pedestrian access only. Access 3 lists beach access, birding, swimming, and wildlife viewing. Access 3B lists beach access, birding, and swimming. Neither lists a restroom, a lifeguard, or a dog rule. If you need a toilet, this is the wrong stop.</p>
<p>Access 10 and Access 13 follow the same pedestrian pattern, with an unpaved trail added to the amenity list. Access 13 is the south end of the public list, on Point of Rocks Road. Treat it as a walk in, not a backup lot for Siesta Beach.</p>
<p>Access 11 is the odd one. The title says no parking, pedestrian access only. The amenity list still includes a lifeguard. The county beaches page names six guarded beaches and does not add Access 11 to that six beach clock. So the directory marks a guard, and the hours page does not print Access 11 hours. If a guarded swim is the reason for the trip, Siesta Beach is the clearer choice. If you are already walking the island and you see a stand at Access 11, read the sign that day. Do not assume the Siesta Beach clock applies to a pedestrian access.</p>
<h2>Access 1 is the dog beach, not a second Siesta Beach</h2>
<p>Siesta Key Beach Access 1 is the island access the directory marks dog friendly with a leash required. The list also includes swimming, birding, and wildlife viewing. It does not list a lifeguard or a restroom. The directory does not state a space count or a fee for Access 1, and Access 1 is not on the hours page list of pedestrian only accesses.</p>
<p>That split catches people who read a Siesta Key headline and bring a dog to the main pavilion. The main beach page is explicit: only service animals. Access 1 is the published pet exception on the island. Maxine Barritt Park in Venice is the other Sarasota beach listing marked dog friendly with a leash required. Those two are not interchangeable with Fort De Soto or Honeymoon Island. The <a href="/guides/best-for-dogs/">dog guide</a> keeps the published rules apart.</p>
<p>If you need a restroom and a dog beach on the same stop, Access 1 does not give you both on the directory we checked. Plan the restroom before you walk down.</p>
<h2>The short list accesses: 4, 5, 7, 8, 9, and 12</h2>
<p>Access 4, 5, 7, 8, and 9 share a short directory list: beach access, birding, swimming, an unpaved trail, and wildlife viewing. Access 12 has the same short list. None of those titles say no parking. None of them list a lifeguard or a restroom. The hours page does not put them in the 24 hour pedestrian group.</p>
<p>That silence is easy to misread. A missing "no parking" title is not a published space count. The directory says parking is available at select county beaches for free, first come, first served. It does not say every numbered access has a lot. If you are driving, Siesta Beach is the access with a printed space count. If you are staying nearby and walking, the short list accesses are how the county maps the shoreline between the main park and the pedestrian only points.</p>
<p>Access 2 is on the directory and is not a page on this site. The title says parking is limited to one accessible space, with no additional parking. Do not treat Access 2 as overflow for the main lot.</p>
<h2>A worked example for a Saturday in season</h2>
<p>Say you have a car, two kids, and no dog. You want a guarded swim and a restroom. Open Siesta Beach first. The county calls it the most parking of any public beach in the county, and it is one of the six beaches on the published lifeguard clock. If the lot is full, the trolley is the published backup, not Access 3. Access 3 has no parking and no restroom on the directory.</p>
<p>Now change one fact. You have a leashed dog and you do not need a guard. Access 1 is the island listing that matches that trip. Siesta Beach does not. If you also need a restroom, look at Maxine Barritt in Venice, which the directory marks dog friendly and lists a restroom. That is a different town, not a walk from the Siesta pavilion.</p>
<p>Last version. You are on foot after 10 p.m. and you only want to reach the wet sand. The hours page says wet sand stays open 24 hours, and it names Access 3, 3B, 10, 11, and 13 as the pedestrian routes that stay open all hours. Dry sand is otherwise listed as 6 a.m. to 10 p.m. Read that split before you set a chair on the dry sand at night.</p>
<h2>What the directory does not say</h2>
<p>The numbered access entries do not describe shelling. They do not print fill times. They do not list beach wheelchairs. Siesta Beach is the island page that talks about quartz sand, wheelchairs, and the mat. If those are the constraints, stay with the main park page and the <a href="/guides/best-for-accessibility/">wheelchair and mat guide</a>.</p>
<p>The directory also does not mark most of these accesses dog friendly. Silence is not permission. Confirm the county dog page before you bring a pet to any access other than Access 1.</p>
<p>Red tide and bacteria are not facts we freeze here. Use the <a href="/guides/red-tide/">red tide guide</a> and the health department map the morning you go. Flag colors are a separate sign. The <a href="/guides/beach-flag-colors/">flag guide</a> explains the state set and does not post today's color.</p>
<h2>Nearby pages that change the plan</h2>
<p><a href="/beaches/turtle-beach/">Turtle Beach</a> is the south end county park with a boat ramp, a fishing pier, a playground, and a restroom. The directory does not list a lifeguard there. <a href="/beaches/turtle-campground/">Turtle Beach Campground</a> is titled as having no beach parking. <a href="/beaches/palmer-point/">Palmer Point</a> is titled no parking, watercraft access only. Those three are not numbered Siesta accesses, and they are easy to confuse with them on a map.</p>
<p>North of the island, <a href="/beaches/lido-beach/">Lido Beach</a> is one of the six guarded county beaches and lists a pool. <a href="/beaches/north-lido/">North Lido</a> is titled no parking. The <a href="/counties/sarasota/">Sarasota County hub</a> keeps the free lot sentence next to the no parking titles.</p>
<p>For the statewide parking split, including state park fees and islands with no car lot, use the <a href="/guides/free-parking/">free parking guide</a>. For the winter guard question, the live site also carries a lifeguards in winter guide. This page stays on Siesta Key accesses.</p>
{faq_block(SIESTA_FAQ)}
<section class="sources"><h2>Sources</h2>
<ul>
<li><a href="https://www.sarasotacountyparks.com/parks-and-facilities/discover-a-park/type-of-park/beaches" rel="nofollow noopener">Sarasota County: beach directory</a></li>
<li><a href="https://sarasotacountyfl.qscend.com/311/knowledgebase/article/1010" rel="nofollow noopener">Sarasota County: beach and parking hours</a></li>
<li><a href="https://www.sarasotacountyparks.com/parks-and-facilities/discover-a-park/destination-parks/siesta-beach" rel="nofollow noopener">Sarasota County: Siesta Beach</a></li>
</ul>
<p class="note">Retrieved 21 Dec 2026. Which FL Beach is not the park manager. See <a href="/methodology/">how we check a page</a>.</p></section>
<p><a href="/beaches/siesta-beach/">Siesta Beach</a> · <a href="/beaches/siesta-access-1/">Access 1</a> · <a href="/beaches/siesta-access-11/">Access 11</a> · <a href="/counties/sarasota/">Sarasota County</a> · <a href="/guides/free-parking/">Free parking</a> · <a href="/beaches/">All beaches</a> · <a href="/regions/">Regions</a></p>
"""


def boat_body():
    fig = figure(
        "/assets/images/pages/island-ferry-approach.jpg",
        "A small passenger boat approaching a low barrier island beach",
        "A boat approaching a low island shore. This is not a photograph of a named park ferry.",
    )
    return f"""<h1>Florida beaches you reach by boat or ferry</h1>
<p class="byline">By Which FL Beach · Last verified 21 Dec 2026</p>
{fig}
<div class="answer"><p>A beach with no car lot is not a free parking beach. In this guide, several of the best known shell islands start at a dock, a ferry, or a private boat. If the day depends on a parked car at the sand, pick a drive up beach in the same county before you leave.</p></div>
<p>This page is for the trip that fails at the water's edge. The park pages below say, in different words, that you do not drive onto the swim beach. We opened those Florida State Parks pages and the Sarasota County directory on 21 Dec 2026. Ferry fares are left out when the park page does not print them.</p>
<h2>How to read a boat only park page</h2>
<p>Look for three sentences. First, how you arrive. Second, whether a land base on the mainland is the swim, or only a parking lot. Third, what the island does not have: restrooms, a lifeguard, a dog rule, a wheelchair. A pretty island photo on a booking site does not answer those.</p>
<p>Also separate a ferry from a private boat. Caladesi names a ferry from Honeymoon Island. Egmont Key names a ferry from Fort De Soto. Anclote Key names a ferry from Tarpon Springs or New Port Richey, and it does not name the operator or a fare. Don Pedro says private boat only. Those are different mornings.</p>
<h2>Caladesi Island: ferry from Honeymoon Island</h2>
<p><a href="/beaches/caladesi-island/">Caladesi Island State Park</a> is the Pinellas island most visitors reach by ferry from Honeymoon Island or by boat. The experiences page lists a 108 slip bayside marina, shelling for conchs, whelks, and olives, and a ban on live shelling. Pets are not allowed on the beach at any time, and they are not allowed on the ferry. Beach wheelchairs are free at the ranger station. Elevated boardwalks lead to the beach. The swimming section does not say whether lifeguards are on duty. Do not borrow the Honeymoon Island rule and paste it here.</p>
<p>The marina fees on that page are for overnight docking, not for a day visitor's car at Honeymoon Island. The experiences page does not list the day use entrance fee. Check the park fees page before you go. If you need a drive up swim with a named pet beach, <a href="/beaches/honeymoon-island/">Honeymoon Island</a> is the park next door. Caladesi is the quieter shell walk, with a boat or ferry in the middle.</p>
<h2>Anclote Key: ferry or boat, and a dog split</h2>
<p><a href="/beaches/anclote-key/">Anclote Key Preserve State Park</a> is the Pasco entry in this guide. The boating section says you can reach the islands by boat or by ferry from Tarpon Springs or New Port Richey. It does not describe a car lot on the island. The swimming section says there are no lifeguards on duty. Pets are not permitted on Anclote Key. Pets are permitted only on North Anclote Bar, on a six foot handheld leash.</p>
<p>The page also says an 1,800 foot section of Three Rooker beach is closed from May 1 to August 1 for nesting shorebirds. Primitive camping is permitted on the very north end of Anclote Key, with no water and no other amenities. Two compostable toilets are described, one at the north end and one near the lighthouse compound. The 110 foot lighthouse was built in 1887 and is open to the public only during special events. If you need a restroom with running water, this is not that park.</p>
<h2>Egmont Key: ferry from Fort De Soto, and no restrooms</h2>
<p><a href="/beaches/egmont-key/">Egmont Key State Park</a> sits in Tampa Bay. The page says the island is accessible only by boat, including the ferry from Fort De Soto. Pets are not allowed on Egmont Key. There are no lifeguards on duty. There are no restroom facilities on the island. Shell collecting is a favorite year round, and live shells are prohibited. The south end is closed as a shorebird refuge.</p>
<p>The history is part of the trip. The page describes Fort Dade, brick paths, and a lighthouse that has stood since 1858. That does not change the packing list. If someone in the group needs a toilet, use the facilities at Fort De Soto before you board. <a href="/beaches/fort-de-soto/">Fort De Soto</a> is the drive up park with the ferry mention. It is not Egmont Key.</p>
<h2>Cayo Costa: boat beach, long Gulf shore</h2>
<p><a href="/beaches/cayo-costa/">Cayo Costa State Park</a> is the Lee County island. The boating section says boaters may visit the beach daily from 8 a.m. to sunset. The beach section describes nearly 9.5 miles of Gulf beach. Shelling is a favorite, and the page names clam, scallop, oyster, and olive shells. It also says most of what you find was, is, or still could be alive. Pets are not allowed on the beaches or in the cabin area. Restrooms are available and accessible. The page does not describe a bridge or a car lot.</p>
<p>Cayo Costa also prints a turtle season line: nesting begins in May and continues through October, and nests are marked. That matches the statewide May 1 start FWC uses for Lee County. The longer season notes are on the <a href="/guides/sea-turtle-nesting-season/">sea turtle nesting guide</a>.</p>
<h2>Don Pedro: the land base is not the swim</h2>
<p><a href="/beaches/don-pedro/">Don Pedro Island State Park</a> is the Charlotte County trap for anyone who trusts a parking pin. The page says the Gulf beach is on Little Gasparilla Island and is accessible only by private boat. The Don Pedro land base is accessible by vehicle and does not offer swimming. Day use docks sit on the bay side. The island has about one mile of Gulf beach, a short walk from the dock. Pets are not allowed on the beach. Beach wheelchairs are free, and the page says there is no park office or ranger station. Island restrooms are available and are not ADA accessible. Land base restrooms are accessible.</p>
<p>If you park at the land base and expect to walk onto the Gulf sand, the park page says that is not how the park works. <a href="/beaches/stump-pass/">Stump Pass</a> is the drive up Charlotte state park beach in this guide.</p>
<h2>Shell Island: ferry from St. Andrews</h2>
<p><a href="/beaches/shell-island/">Shell Island</a> is the Bay County barrier island. The <a href="/beaches/st-andrews/">St. Andrews</a> page says Shell Island can be accessed only by boat, and it calls the official ferry the easiest way across. The hours block on the park page we opened 21 Dec 2026 says in season, March to September, 9 a.m. to 2 p.m., and out of season, October to February, 10 a.m. to 1 a.m. The swimming section says trips to Shell Island are limited to seasonal dates only, from March until Labor Day weekend. Those two blocks do not say the same thing. Read the park page the week you go, and do not treat the printed 1 a.m. line as a plan until the park confirms it.</p>
<p>The St. Andrews page does not inventory Shell Island restrooms or wheelchairs. Pets are not allowed at the St. Andrews beach. The page does not grant a pet exception for Shell Island. The island's name is not a shelling report. The park page does not say what shells you will find there.</p>
<h2>Palmer Point: watercraft only, not a state park ferry</h2>
<p><a href="/beaches/palmer-point/">Palmer Point Beach</a> is a Sarasota County listing titled no parking, watercraft access only. It is not a Florida State Parks ferry island. The directory lists swimming, fishing, a kayak launch, and an unpaved trail. If you do not have a boat or a kayak, this is not a backup for Siesta Beach.</p>
<h2>A packing list that matches the pages</h2>
<p>Bring water. Egmont Key has no restrooms, and Anclote describes compostable toilets and no running water. Bring a bag for trash. Do not plan a dog walk on Caladesi, Egmont, Cayo Costa's beach, or Don Pedro's beach. If you need a beach wheelchair, Caladesi and Don Pedro say one is free. Anclote, Egmont, Cayo Costa, and Shell Island do not list one on the pages we checked.</p>
<p>Check the ferry clock the morning you go. Weather can cancel a boat. The park pages say as much in different places. We do not post today's sailing.</p>
<p>For empty shells versus live shells, use the <a href="/guides/best-shelling/">shelling guide</a> and the FWC recreational shell page. For drive up lots, use the <a href="/guides/free-parking/">free parking guide</a>. A missing lot is a constraint, the same as a dog rule.</p>
{faq_block(BOAT_FAQ)}
<section class="sources"><h2>Sources</h2>
<ul>
<li><a href="https://www.floridastateparks.org/parks-and-trails/caladesi-island-state-park/experiences-amenities" rel="nofollow noopener">Florida State Parks: Caladesi Island</a></li>
<li><a href="https://www.floridastateparks.org/parks-and-trails/anclote-key-preserve-state-park/experiences-amenities" rel="nofollow noopener">Florida State Parks: Anclote Key</a></li>
<li><a href="https://www.floridastateparks.org/parks-and-trails/egmont-key-state-park/experiences-amenities" rel="nofollow noopener">Florida State Parks: Egmont Key</a></li>
<li><a href="https://www.floridastateparks.org/parks-and-trails/cayo-costa-state-park/experiences-amenities" rel="nofollow noopener">Florida State Parks: Cayo Costa</a></li>
<li><a href="https://www.floridastateparks.org/parks-and-trails/don-pedro-island-state-park/experiences-amenities" rel="nofollow noopener">Florida State Parks: Don Pedro Island</a></li>
<li><a href="https://www.floridastateparks.org/parks-and-trails/st-andrews-state-park/experiences-amenities" rel="nofollow noopener">Florida State Parks: St. Andrews</a></li>
<li><a href="https://www.sarasotacountyparks.com/parks-and-facilities/discover-a-park/type-of-park/beaches" rel="nofollow noopener">Sarasota County: beach directory</a></li>
</ul>
<p class="note">Retrieved 21 Dec 2026. See <a href="/methodology/">how we check a page</a>.</p></section>
<p><a href="/guides/free-parking/">Free parking</a> · <a href="/guides/best-shelling/">Shelling</a> · <a href="/beaches/">All beaches</a> · <a href="/regions/gulf/">Gulf Coast</a> · <a href="/regions/">Regions</a></p>
"""


def turtle_body():
    fig = figure(
        "/assets/images/pages/turtle-crawl-dawn.jpg",
        "Faint tracks in beach sand at dawn leading toward a nest site",
        "Tracks in sand at dawn. This is not a photograph of a marked nest on a named beach.",
    )
    return f"""<h1>Sea turtle nesting season on Florida beaches</h1>
<p class="byline">By Which FL Beach · Last verified 21 Dec 2026</p>
{fig}
<div class="answer"><p>From spring through October, a Florida beach day can share the sand with marked nests. The dates are not the same in every county. FWC publishes the season. Local parks mark the nests. This guide is general information for planning a visit. It is not a wildlife permit and it is not a substitute for the posted signs.</p></div>
<p>People pick a beach for parking, a lifeguard, or a quiet walk. Nesting season adds a fourth constraint. A marked nest is not a decoration. FWC's beach cleaning page says nesting habitat includes sandy beaches on the Atlantic, the Gulf, and the Straits of Florida, from the high tide line to the top of the dune or seawall. That is a wide strip. It covers the dry sand where people set chairs.</p>
<p>We are not posting nest counts. Counts change every week, and FWC and local permit holders keep those records. What follows is the season, the lighting rule, and the practical choices that follow from the agency pages.</p>
<h2>The season FWC prints</h2>
<p>On the <a href="https://myfwc.com/wildlifehabitats/wildlife/sea-turtle/beach-activities/beach-cleaning-guidelines/" rel="nofollow noopener">FWC mechanical beach cleaning guidelines</a>, the common questions section says sea turtle nesting season starts March 1 in Brevard through Broward counties, where most leatherback nesting occurs. In all other counties, May 1 is the start. Most nesting is finished by September, and the season extends through October 31, when most eggs have hatched. The page cites Florida Administrative Code 62B-55.</p>
<p>That split matters on this site. <a href="/beaches/sebastian-inlet/">Sebastian Inlet</a> is in Indian River County, so the March 1 start applies. <a href="/beaches/fort-pierce-inlet/">Fort Pierce Inlet</a> is in St. Lucie County, also on the March 1 list. <a href="/beaches/macarthur-beach/">MacArthur Beach</a> is in Palm Beach County, same early start. <a href="/beaches/hugh-taylor-birch/">Hugh Taylor Birch</a> is in Broward, the south end of that March through October window. Gulf beaches in this guide, including Siesta Beach, Fort De Soto, and the Panhandle parks, follow the May 1 start unless a local page says otherwise.</p>
<p>Cayo Costa's park page uses a shorter line: nesting begins in May and continues through October, and nests are marked. That matches the May 1 rule for Lee County. If a park page and the FWC season ever disagree, read both and follow the stricter posted rule.</p>
<h2>What a marked nest looks like from a visitor's side</h2>
<p>FWC's cleaning rules describe nests left in place as marked with a circle of tape or string, plus a marker at the dune or seawall in case the beach markers wash out. You do not need to know the survey protocol to do the useful thing. Stay out of the marked circle. Do not pull up stakes because they spoil a photo. Do not fill a hole because it looks like trash.</p>
<p>Crawls, the tracks a turtle leaves, can show up at dawn. A crawl is not always a nest. Surveyors make that call. Visitors should leave the tracks alone either way. Mechanical cleaning can erase the evidence FWC uses to track the species. That is why the cleaning rules exist. It is also why a visitor should not rake a stretch of beach "to help."</p>
<h2>Lights: the three rules FWC repeats</h2>
<p>The <a href="https://myfwc.com/wildlifehabitats/wildlife/sea-turtle/lighting/" rel="nofollow noopener">FWC sea turtle lighting page</a> is written mainly for property owners, and it is still useful if you rent a beachfront place. The three rules are keep it low, keep it long, and keep it shielded. Long means long wavelength light, 560 nanometers or greater, which the page describes as amber, orange, or red. Shielded means the fixture points down and the bulb is not visible from the beach.</p>
<p>The same page says decorative lights visible from the beach should stay off until after nesting season ends on October 31. Interior lights count. Close the curtains. A bright rental living room can undo a shielded porch light. If you are only visiting for the day, the lighting rule still matters at dusk. Flash photography and phone lights pointed inland are a smaller issue than a condo wall of white light, but hatchlings key on the brighter horizon. Give them the dark beach.</p>
<h2>How nesting season changes a beach pick</h2>
<p>If you want a guarded swim in July, nesting season does not cancel that. Siesta Beach still has a published lifeguard window. What changes is the furniture. Some towns limit holes, tents, or furniture left overnight. Those local rules are not uniform, and we do not invent a statewide furniture ban. Read the county page and the signs at the access you chose.</p>
<p>If you want a dawn walk, expect surveyors on some beaches. Give them room. If you see a nest that looks washed out or a turtle in trouble, FWC asks people to use Wildlife Alert rather than handling the animal. The contact details are on the <a href="https://myfwc.com/wildlifehabitats/wildlife/sea-turtle/" rel="nofollow noopener">FWC Sea Turtle Program page</a>.</p>
<p>Boat only islands are not exempt. Cayo Costa prints the May through October line. Anclote Key prints a separate shorebird closure on Three Rooker from May 1 to August 1. Birds and turtles can both be nesting in the same months. A closed stretch is closed even if the rest of the island is open.</p>
<h2>A worked example: two counties, two start dates</h2>
<p>A family in Sarasota in April can still treat the beach as off season for turtles under the FWC county rule, because Sarasota starts May 1. The same family in Palm Beach in April is already inside the March 1 season. If they drive from West Palm to Siesta for spring break, the rule changes at the county line. Check the county, not the hotel brand.</p>
<p>In November, the statewide season has ended. Late nests can still be on a beach. FWC's conservation handbook discusses late season nests that incubate past October 31. If you still see markers in November, leave them. The season end date is not a license to pull stakes.</p>
<h2>What this site will not do</h2>
<p>We will not tell you a beach is clear of nests. We will not rank beaches by nest density. We will not give medical or legal advice about wildlife handling. The useful planning facts are the season dates, the lighting rules, and the park pages that mention nesting or a seasonal closure.</p>
<p>Pair this guide with the <a href="/guides/how-to-pick-a-florida-beach/">how to pick guide</a> for parking and dogs, and with the <a href="/guides/beach-flag-colors/">flag guide</a> for swim conditions. Nesting season and surf flags are different signs. A green flag does not mean the dune is free of nests.</p>
<p>Red tide is a third, separate check. Use the <a href="/guides/red-tide/">red tide guide</a> the morning you go. A quiet nesting beach can still have a water quality advisory.</p>
<h2>County pages worth opening before a summer trip</h2>
<p>On the Atlantic, start with the county hub for the beach you want: <a href="/counties/indian-river/">Indian River</a>, <a href="/counties/st-lucie/">St. Lucie</a>, <a href="/counties/palm-beach/">Palm Beach</a>, or <a href="/counties/broward/">Broward</a>. Those four sit in the March 1 group. On the Gulf, <a href="/counties/sarasota/">Sarasota</a>, <a href="/counties/pinellas/">Pinellas</a>, and <a href="/counties/lee/">Lee</a> follow the May 1 start. The Keys pages sit in Monroe County. FWC's cleaning page uses May 1 to October 31 for counties outside the Brevard through Broward group, and it also discusses Monroe in the cleaning section. Read the local park page for the beach you chose.</p>
<p>State park pages sometimes add their own line. Cayo Costa does. Egmont Key talks about a shorebird refuge rather than turtles. Anclote talks about shorebirds on Three Rooker. Read the wildlife section, not only the swimming section.</p>
{faq_block(TURTLE_FAQ)}
<section class="sources"><h2>Sources</h2>
<ul>
<li><a href="https://myfwc.com/wildlifehabitats/wildlife/sea-turtle/beach-activities/beach-cleaning-guidelines/" rel="nofollow noopener">FWC: mechanical beach cleaning guidelines and nesting season dates</a></li>
<li><a href="https://myfwc.com/wildlifehabitats/wildlife/sea-turtle/lighting/" rel="nofollow noopener">FWC: sea turtles and lights</a></li>
<li><a href="https://myfwc.com/wildlifehabitats/wildlife/sea-turtle/" rel="nofollow noopener">FWC: Sea Turtle Program</a></li>
<li><a href="https://www.floridastateparks.org/parks-and-trails/cayo-costa-state-park/experiences-amenities" rel="nofollow noopener">Florida State Parks: Cayo Costa</a></li>
</ul>
<p class="note">Retrieved 21 Dec 2026. General information only. See <a href="/disclaimer/">the disclaimer</a>.</p></section>
<p><a href="/guides/how-to-pick-a-florida-beach/">How to pick a Florida beach</a> · <a href="/guides/beach-flag-colors/">Flag colors</a> · <a href="/beaches/">All beaches</a> · <a href="/regions/atlantic/">Atlantic Coast</a> · <a href="/regions/">Regions</a></p>
"""


def main():
    write_page(
        "/guides/siesta-key-beach-accesses/",
        "Siesta Key Beach Accesses | Which FL Beach",
        "Siesta Key numbered accesses differ on parking, dogs, and lifeguards. The hours page names five pedestrian only points.",
        "Siesta Key beach accesses: parking, dogs, and lifeguards",
        siesta_body(),
        [("/", "Home"), ("/guides/siesta-key-beach-accesses/", "Siesta Key beach accesses")],
        SIESTA_FAQ,
    )
    write_page(
        "/guides/boat-only-florida-beaches/",
        "Boat Only Florida Beaches | Which FL Beach",
        "Florida beaches in this guide that the park page says you reach by boat or ferry, with the land base traps.",
        "Florida beaches you reach by boat or ferry",
        boat_body(),
        [("/", "Home"), ("/guides/boat-only-florida-beaches/", "Boat only Florida beaches")],
        BOAT_FAQ,
    )
    write_page(
        "/guides/sea-turtle-nesting-season/",
        "Sea Turtle Nesting Season | Which FL Beach",
        "FWC nesting season dates by county, lighting rules, and how a marked nest changes a Florida beach day.",
        "Sea turtle nesting season on Florida beaches",
        turtle_body(),
        [("/", "Home"), ("/guides/sea-turtle-nesting-season/", "Sea turtle nesting season")],
        TURTLE_FAQ,
    )
    print("wrote 3 guides")

if __name__ == "__main__":
    main()
