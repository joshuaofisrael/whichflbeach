#!/usr/bin/env python3
"""Add a second unique section to hubs still under 500 words."""
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

MORE = {
"counties/bay/index.html": """
<h2>A practical order for a Bay County day</h2>
<p>Start with the constraint that would ruin the day. A car at the sand points to St. Andrews or Camp Helen. A boat afternoon points to Shell Island, and only after you have read the ferry block on the St. Andrews page. A beach wheelchair on the park page points to Camp Helen or St. Andrews, not to an island the page does not inventory.</p>
<p>St. Andrews also prints boat launch fees: 12 dollars for one person with a boat, and 16 dollars for two to eight people with a boat. That is a launch fee, not a Shell Island ferry fare. The park page does not print a ferry ticket price in the hours block we copied. If a fare matters, read the concessionaire page the park links, and do not treat our silence as a free ride.</p>
<p>Camp Helen is the quieter park between the Gulf and Lake Powell. The page lists a beach wheelchair and no lifeguards. If the group wants a jetty, a campground, or a ferry, that is St. Andrews. If the group wants the smaller park, that is Camp Helen. Do not mix the two amenity lists.</p>
<p>Red tide and bacteria stay on the live maps. A Panhandle beach can still have a Gulf bloom. Check FWC the morning you go, then the flag at the park.</p>
""",
"counties/broward/index.html": """
<h2>What Hugh Taylor Birch does not answer</h2>
<p>The park page is the source for the 252 spaces and the beach wheelchair at the ranger station. It is not a citywide guide to Fort Lauderdale beach parking. If you are headed to a municipal lot rather than the park, this county hub will not give you that fee. We only cover beaches we can cite.</p>
<p>The wheelchair is at the ranger station, so the first stop is the station, not the sand. If the chair is the reason for the trip, call ahead through the channel the park names. We do not print the phone number here.</p>
<p>From March through October, Broward is inside FWC's nesting season. A morning walk can cross marked nests even when the swim looks ordinary. Leave the markers. If you stay overnight on the beachfront, the FWC lighting page asks for low, long wavelength, shielded lights.</p>
<p>Palm Beach County's MacArthur Beach is the next state park north in this guide. Compare wheelchair notes on those two pages. Broward stays the Birch page.</p>
""",
"counties/charlotte/index.html": """
<h2>Drive up or boat: decide before you pack</h2>
<p>Stump Pass is the Charlotte beach you can drive to in this guide. The park page ties it to winter shelling, free wheelchairs, and no lifeguards. Don Pedro is the Charlotte beach you cannot drive to. The land base parking does not put you on the Gulf sand.</p>
<p>If the group includes someone who cannot walk far, Stump Pass is the page that lists free wheelchairs. Don Pedro also says beach wheelchairs are free, and it says there is no park office or ranger station. Asking "park staff" on an island is a different plan from asking at a drive up gate.</p>
<p>Winter shelling is a park page phrase, not a promise of a full bag. Lee County's live shell ban does not automatically apply in Charlotte, but the park can still ban live shells. Read the Stump Pass page and the FWC shell page.</p>
<p>Gasparilla Island in Lee County is the next drive up state park south of this pair. Do not use a Don Pedro land base pin as a substitute for Gasparilla.</p>
""",
"counties/collier/index.html": """
<h2>Lots, chairs, and the shelling claim</h2>
<p>Delnor Wiggins is the only Collier beach in this guide, so the county hub is really a park hub. The page names four beach lots. That is more specific than a silent parking note, and it still is not a fill time. On a busy weekend, have Lee County's Lovers Key in mind, and remember Lovers Key's own page warns that its lot fills.</p>
<p>The park lists both manual and electric beach wheelchairs. That is rarer than a single manual chair. Ask the park which chair is available that day. An electric chair is not useful if only the manual chair is free.</p>
<p>The park page's shelling claim is the park's claim. It is not a guarantee of shells on the morning you go. Low tide is the usual advice on Gulf park pages. We do not post today's tide. Live shells stay under FWC rules and the park ban.</p>
<p>Collier follows the May 1 turtle start. From May through October, the four lots still lead to a beach that can have marked nests. The lots do not change that.</p>
""",
"counties/duval/index.html": """
<h2>Little Talbot or Big Talbot</h2>
<p>Choose Little Talbot if the day is a swim, a shell walk, or a beach wheelchair. The park page lists two chairs, shelling, fossil shark teeth, and no lifeguards. Choose Big Talbot if the day is the Boneyard Beach walk. The page describes the fallen trees and bans collecting the driftwood. A swim plan and a driftwood photo plan are different parks.</p>
<p>The 3 dollar lot fee at Big Talbot does not cover every stop. The wayside picnic area at the south end has no entry fee, the picnicking section says. If you only want that picnic stop, the flat rate is the wrong assumption. If you want the beach lots, the 3 dollar line is the one that applies.</p>
<p>Neither park is a guarded swim on the pages we cite. Duval's May 1 turtle start still applies. Shark teeth on Little Talbot's list are fossils, not a collecting license for live shells. Read the park shell rule.</p>
<p>Amelia Island State Park in Nassau is the horse beach page. Do not bring a horse plan to a Talbot park unless that park page says so. It does not.</p>
""",
"counties/escambia/index.html": """
<h2>Gulf water or Intracoastal water</h2>
<p>Ask that question first. Perdido Key is the Gulf page. Big Lagoon is the Intracoastal page. A visitor who wants to say they swam in the Gulf should not book the day around Big Lagoon and then feel misled. The park page is doing you a favor by saying the water is not the Gulf.</p>
<p>Big Lagoon is still the more specific fee page. The hours page prints vehicle, single occupant, pedestrian, and boat launch prices. Perdido Key's chairs are requested through Big Lagoon, the park page says. That is an administrative link between the parks, not a statement that the beaches are the same.</p>
<p>Neither page is a lifeguard promise in the notes we keep. Escambia follows the May 1 turtle start. Winter shelling is on the Perdido page. If shells are the trip, read that page and the FWC live shell rules.</p>
<p>Walton County parks are the next Panhandle cluster east. Escambia stays the split between Perdido and Big Lagoon.</p>
""",
"counties/franklin/index.html": """
<h2>Long park beach or named Bald Point swim</h2>
<p>St. George Island is the long beach page, with mats at named accesses and several kinds of beach chair. Bald Point is two named swims, Sunrise and North End, each with a mat. If someone needs a mat, both parks can work, and the access name still matters. A mat at one St. George access does not mean every boardwalk has one.</p>
<p>Sunrise Beach shares a beach wheelchair, the park page says. North End has a fishing pier the page also fits with a mat. If the day is fishing plus a mat, North End is the more specific page. If the day is a long walk, St. George is the 9 mile description.</p>
<p>No lifeguards on these pages. Franklin follows the May 1 turtle start. Shelling is on the St. George page. Bald Point pages are quieter on shells. Do not copy St. George's shell line onto Bald Point.</p>
<p>Bay County sits west. Franklin stays the Forgotten Coast set in this guide.</p>
""",
"counties/hillsborough/index.html": """
<h2>What to settle before the ferry</h2>
<p>Egmont Key fails as a casual backup. No restrooms, no pets, no lifeguards, no car lot. If any of those is a hard need, stay at Fort De Soto or pick another drive up beach. The island's history and shells are real on the park page. They do not add a toilet.</p>
<p>The ferry from Fort De Soto is the usual way in. Confirm that the ferry is running the day you go. Weather and season can change a boat schedule. We do not post today's sailing.</p>
<p>The south end closure is a shorebird refuge, not a suggestion. Stay out of the closed end. Shelling is allowed with a live shell ban. Bring water. The park page is blunt about the missing restrooms.</p>
<p>Hillsborough has no other beach in this guide. If Egmont does not fit, leave the county hub and open Pinellas or Manatee.</p>
""",
"counties/indian-river/index.html": """
<h2>The cove, the inlet, and the March season</h2>
<p>Sebastian Inlet is the only Indian River beach in this guide. The park page recommends a protected cove for children. That is a useful line, and it is not a lifeguard line. The same page says there are no lifeguards. A cove can still have current near an inlet. Read the flag.</p>
<p>March 1 is the turtle season start here. Spring break visitors are already in season. Marked nests belong to the survey, not to a sand castle. Beachcombing is on the park page. Live shells still follow FWC.</p>
<p>Surf is on the park page. We do not post today's wave height. If the group wants a guarded summer swim, this is not the Anastasia page. Anastasia's guards are a St. Johns fact, and only from Memorial Day through Labor Day.</p>
<p>Fort Pierce Inlet in St. Lucie is the next inlet park south. Compare wheelchair and snorkel notes there. Indian River stays Sebastian.</p>
""",
"counties/lee/index.html": """
<h2>Three parks, three ways to get the day wrong</h2>
<p>The first mistake is driving to Cayo Costa. The park page describes boat access and a daily window from 8 a.m. to sunset. There is no bridge in that description. The second mistake is treating Lovers Key as a sure lot. The park page warns the lot fills on busy weekends. The third mistake is taking a live shell in Lee County. FWC's Lee rule is stricter than the statewide default.</p>
<p>Gasparilla Island is the Boca Grande drive up park, with winter shelling and several named lots. If Lovers Key is full, Gasparilla is the other Lee drive up page in this guide. It is not a short hop in every traffic pattern, so check the drive before you promise it.</p>
<p>Cayo Costa's shell list names clam, scallop, oyster, and olive shells, and it warns that most finds were or could still be alive. That warning plus the Lee live shell ban means a live olive is not a souvenir. Empty shells are the safer reading of the rule. Confirm on the FWC page.</p>
<p>Pets stay off Cayo Costa's beaches. Lovers Key and Gasparilla have their own pet lines on the beach pages. Read the park you chose.</p>
""",
"counties/manatee/index.html": """
<h2>Three guarded beaches, three different pages</h2>
<p>The county lifeguard page names Coquina, Cortez, and Manatee Public as the guarded county beaches. That does not make the three pages identical. Manatee Public prints an all year clock. Coquina lists a playground and beach wheelchairs. Cortez is named as guarded and stays quiet on the lot and the chair. If a wheelchair is the need, open Coquina or Manatee Public first.</p>
<p>Dogs are not allowed on the beaches, the lifeguard page says. A hotel on Anna Maria does not change that. Siesta Key's Access 1 dog rule does not travel north into Manatee.</p>
<p>The live shell limit in Manatee is two live shells of any single species per day, with exceptions, and sand dollars and starfish count. That is a county rule on the FWC page. Empty shells are a different question. The Coquina page is on the shelling list because the park page mentions shells.</p>
<p>Sarasota's guarded beaches use a 10 a.m. to 4:45 p.m. clock on the county directory. Manatee Public uses 9 a.m. to 5 p.m. in the cooler months. Do not mix the clocks.</p>
""",
"counties/miami-dade/index.html": """
<h2>County beach or state park</h2>
<p>Crandon is the county beach. Bill Baggs is the state park. The parking systems differ. Crandon prints a county price and a large lot. Bill Baggs uses state park admission. If the budget is the constraint, read both fee lines before you pick the Key Biscayne park with the nicer photo.</p>
<p>Access needs also split. Crandon lists beach wheelchairs. Bill Baggs lists a mat at access 6, plus swimming chairs and beach chairs. A mat and a wheelchair are not the same tool. The <a href="/guides/best-for-accessibility/">accessibility guide</a> keeps those apart.</p>
<p>Miami-Dade's turtle season starts May 1. Broward, just north, starts March 1. A March trip that crosses the county line can cross the season line too.</p>
<p>Neither page is a substitute for the flag or the bacteria map. Key Biscayne water is still Atlantic water. Check the live sources the morning you go.</p>
""",
"counties/nassau/index.html": """
<h2>The horse rule is a contact rule</h2>
<p>Amelia Island State Park is the only Nassau beach in this guide. The horse sentence is the distinctive fact, and it comes with a contact step. The page says a rider must contact the ranger station ahead, and daily capacity limits may apply. Showing up with a trailer and no call is not what the page describes.</p>
<p>Shorebird nesting closures, especially at the southern point from March through September, can close the stretch a walker wanted. Read that note even if you never bring a horse.</p>
<p>The park page does not list lifeguards. Nassau follows the May 1 turtle start. Duval's Talbot parks are the next pages south. Keep Nassau and Duval rules on their own pages.</p>
<p>If the trip is only a swim and a lot, still open the Amelia page for the fee and the access notes. This hub does not replace that page.</p>
""",
"counties/okaloosa/index.html": """
<h2>Space count, fee, and a second park</h2>
<p>Henderson Beach is the only Okaloosa beach in this guide. The 422 day use spaces are a published count, not a promise of an open space at noon. The hours page prints the vehicle fee. Read both pages. The experiences page alone can leave you surprised at the gate.</p>
<p>The beach wheelchair is on the park page. Ask the park how to get it that day. Sunset is mentioned on the page. That is a direction and view note, not a guarantee of a clear evening.</p>
<p>If Henderson is full, Walton County's Grayton, Topsail, and Deer Lake are the next state park pages west in this guide. They do not share Henderson's space count. Open those pages rather than circling Destin without a backup.</p>
<p>Okaloosa follows the May 1 turtle start. Pets follow the park rule. Confirm before you bring a dog.</p>
""",
"counties/palm-beach/index.html": """
<h2>MacArthur is a park day, not a town beach day</h2>
<p>John D. MacArthur Beach State Park is the only Palm Beach beach in this guide. Nearly two miles of Atlantic beach, three free wheelchairs, and shelling are the park page facts. Municipal beaches in the county are outside this guide unless we add a cited page later.</p>
<p>The three wheelchairs are free, the page says. Ask the park rather than assuming one is waiting at the dune. Shelling is on the park list. Live shells still follow FWC and the park rule.</p>
<p>March 1 starts turtle season here. A February visit is before that start. A March visit is not. Lighting rules apply to beachfront stays through October 31.</p>
<p>Broward and St. Lucie are the neighboring county hubs. Palm Beach stays the MacArthur page.</p>
""",
"counties/pinellas/index.html": """
<h2>Four parks, four different yes answers</h2>
<p>A dog on the sand is a Fort De Soto designated beach or a Honeymoon Island pet beach, not Sand Key's beach and not Caladesi's ferry. A free beach wheelchair is on the Honeymoon and Caladesi pages. A printed county parking fee is on the Fort De Soto page. A ferry to a quieter island is Caladesi from Honeymoon, or Egmont from Fort De Soto.</p>
<p>Summer guards at Fort De Soto and Sand Key do not cover December. The county notice puts those guards from April to September. Manatee and Sarasota are the nearby counties with winter guard clocks. If a January guarded swim is the need, Pinellas is the wrong county in this guide.</p>
<p>Caladesi pets are banned on the ferry and the beach. Honeymoon's pet beach is the workaround if the dog is the constraint and you still want that stretch of coast. Read both pages. Do not buy a ferry ticket and then discover the dog cannot board.</p>
<p>Sand Key says hourly and daily rates apply and does not print the dollar amount on the page we cite. Fort De Soto prints 6 dollars. Those are different parking systems inside one county.</p>
""",
"counties/st-johns/index.html": """
<h2>Summer guards or a quieter park</h2>
<p>Anastasia is the St. Johns page with a summer lifeguard window, a Mobi-Mat, and a printed admission. North Peninsula is the page with shelling, surfing, and no lifeguard. If a child needs a guarded swim in July, Anastasia is the match. If the day is a surf or shell walk, North Peninsula is the other page.</p>
<p>Anastasia's 350 spaces are tied to the fee on the park page. That is a count, not a fill time. Holiday mornings can still fill a counted lot. Have North Peninsula in mind if the gate line is the risk, and accept that you are giving up the summer guard window.</p>
<p>The Mobi-Mat is an access fact. It is not a beach wheelchair. If someone needs a chair, read the Anastasia page for what it actually lists. Do not assume a mat replaces a chair.</p>
<p>St. Johns follows the May 1 turtle start. Duval sits north. The Atlantic hub has the coast wide notes.</p>
""",
"counties/st-lucie/index.html": """
<h2>Inlet beach, firm bottom, March season</h2>
<p>Fort Pierce Inlet is the only St. Lucie beach in this guide. The firm bottom note matters if someone expects soft sand underfoot. Snorkeling and shells are on the park page. The wheelchair is a request at the gate. No lifeguards are listed.</p>
<p>March 1 starts turtle season. A spring visit is already in season. The inlet can have current that a straight beach does not. Read the flag. We do not post today's inlet conditions.</p>
<p>Sebastian Inlet in Indian River is the comparison page, with a cove note for children. Fort Pierce is the firm bottom and snorkel page. Open both if the group is split between those needs.</p>
<p>Live shells follow FWC. The park page's shelling line is not a live shell permit.</p>
""",
"counties/walton/index.html": """
<h2>Half mile, one mile, or 3.2 miles</h2>
<p>Deer Lake is the half mile beach with a boardwalk and shells on the park page. Grayton is the mile with mats and a wheelchair you arrange ahead. Topsail is the 3.2 mile preserve with a tram and beach wheelchairs. Pick the length and the access tool first. The white sand is the shared picture. The logistics are not shared.</p>
<p>Grayton's arrange ahead line is easy to miss. If the chair is the need, do that before you drive. Topsail's tram matters if the walk from the lot to the sand is the problem. Deer Lake's boardwalk is the short park's access note.</p>
<p>No lifeguards on these three pages. Walton follows the May 1 turtle start. Topsail talks about sea beans. That is not a shelling listing. Deer Lake is the Walton page on the shelling list.</p>
<p>Henderson Beach in Okaloosa is the next state park east, with a printed space count and fee. Walton stays these three parks.</p>
""",
"regions/index.html": """
<h2>How to use the four coasts</h2>
<p>If you already know the town, skip the coast essay and open the county. If you only know you want Gulf water, start with the Gulf hub and then pick a county. If you want a winter lifeguard, the live site's winter guard guide and the Manatee and Sarasota pages are the places that publish those clocks. If you want a boat island, start with the boat only guide rather than a region card.</p>
<p>The homepage picker filters by region, dogs, lifeguards, access, shells, and kids. It uses the same facts as the beach pages. It does not know today's red tide. After you pick a beach, open the agency link and the live maps.</p>
<p>County hubs that used to be a card list now carry their own planning notes. Use those when two beaches in the same county look alike on a map and behave differently on the park page.</p>
""",
"regions/keys/index.html": """
<h2>Name the shore before you name the park</h2>
<p>Bahia Honda is the clearest example. Loggerhead, Calusa, and Sandspur are three pages because the park page treats them as different shores. A family that wants shallow Atlantic water and a family that wants the bay side should not share one pin and hope.</p>
<p>Pennekamp is the other split. Cannon Beach is the snorkel page with artifacts in shallow water. Far Beach is the swim and sit page. If the group is split between snorkelers and sitters, those two pages are the plan, not a single Pennekamp average.</p>
<p>Fort Zachary Taylor is the Key West swim the park page highlights, with a rocky bottom. Bring the footwear that matches rock, not the footwear that matches Siesta sand. Curry Hammock's full lot line is the Middle Keys parking warning. Long Key is the wheelchair and shallow swim page.</p>
<p>Open the Monroe County hub for the full set, then the named beach. The Keys are not a Gulf sunset coast. Check the shore direction on the beach page.</p>
""",
}

def words(html):
    import html as htmllib
    m = re.search(r'<main[^>]*>(.*)</main>', html, re.S)
    text = htmllib.unescape(re.sub(r'<[^>]+>', ' ', m.group(1)))
    return len(re.findall(r"[A-Za-z0-9']+", text))

def main():
    for rel, extra in MORE.items():
        fp = ROOT / rel
        text = fp.read_text(encoding='utf-8')
        if extra.strip() in text:
            continue
        # insert before the cards or county list
        if '<ul class="cards">' in text:
            text = text.replace('<ul class="cards">', extra + '<ul class="cards">', 1)
        elif '<h2>Counties</h2>' in text:
            text = text.replace('<h2>Counties</h2>', extra + '<h2>Counties</h2>', 1)
        elif '<h2>Regions</h2>' in text:
            text = text.replace('<h2>Regions</h2>', extra + '<h2>Regions</h2>', 1)
        else:
            text = text.replace('</article>', extra + '</article>', 1)
        fp.write_text(text, encoding='utf-8')
        print(words(text), rel)

if __name__ == '__main__':
    main()
