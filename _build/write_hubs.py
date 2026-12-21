#!/usr/bin/env python3
"""Expand county and region hubs with unique intros. Keep existing cards."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FIGS = {
    "gulf": ('/assets/images/pages/gulf-quartz-shore.jpg', 'Pale Gulf sand and calm water', 'A Gulf shore. Not a photo of a named park.'),
    "atlantic": ('/assets/images/pages/atlantic-dune-walkover.jpg', 'Wooden walkover to an Atlantic beach', 'An Atlantic shore. Not a photo of a named park.'),
    "panhandle": ('/assets/images/pages/panhandle-white-dunes.jpg', 'White sand dunes and sea oats', 'Panhandle dunes. Not a photo of a named park.'),
    "keys": ('/assets/images/pages/keys-shallow-shore.jpg', 'Clear shallow water on a Keys shore', 'A Keys shore. Not a photo of a named park.'),
    "shell": ('/assets/images/pages/empty-shells-tide-line.jpg', 'Empty shells at the tide line', 'Empty shells. Not a photo of a named beach.'),
    "boat": ('/assets/images/pages/island-ferry-approach.jpg', 'Boat approaching a low island', 'A boat near an island. Not a named ferry.'),
    "access": ('/assets/images/pages/neighborhood-beach-access.jpg', 'Path through coastal vegetation to the sand', 'A path to the sand. Not a named access.'),
}

def fig(key):
    src, alt, cap = FIGS[key]
    return (
        '<figure class="article-thumb"><a href="/image-policy/">'
        f'<img src="{src}" alt="{alt}" width="1200" height="675"></a>'
        f'<figcaption>{cap} <a href="/image-policy/">Source</a></figcaption></figure>'
    )

COUNTIES = {
"bay": ("panhandle", """
<p>Bay County in this guide is three Florida State Parks pages, not the whole Panama City Beach strip. <a href="/beaches/st-andrews/">St. Andrews</a> is the drive up park with more than a mile and a half of beach, a jetty, and a ferry toward Shell Island. <a href="/beaches/shell-island/">Shell Island</a> is the boat or ferry island. <a href="/beaches/camp-helen/">Camp Helen</a> sits between the Gulf and Lake Powell, with a beach wheelchair on the park page and no lifeguards.</p>
<p>The planning split is simple. If you need a car at the sand, start with St. Andrews or Camp Helen. If you want the island, read the St. Andrews ferry hours before you promise anyone a Shell Island afternoon. The park page we opened on 21 Dec 2026 prints in season ferry hours of 9 a.m. to 2 p.m. from March to September, and it also says Shell Island trips run from March until Labor Day weekend. Those lines are not identical. Read the park page the week you go.</p>
<p>Pets are not allowed at the St. Andrews beach. Camp Helen's page is the one that lists a beach wheelchair. Shell Island's amenities are not inventoried on the St. Andrews page. Do not assume the mainland restrooms travel with the ferry.</p>
<p>For boat only packing, use the <a href="/guides/boat-only-florida-beaches/">boat and ferry guide</a>. For parking fees on other coasts, use <a href="/guides/free-parking/">free parking</a>. Bay County pages here do not replace the live flag or the FWC red tide map.</p>
"""),
"broward": ("atlantic", """
<p>Broward County in this guide is one state park: <a href="/beaches/hugh-taylor-birch/">Hugh Taylor Birch</a> in Fort Lauderdale. The park opens onto the city beach. The page lists 252 spaces and a beach wheelchair at the ranger station. That is a different trip from a hotel beach on A1A, even if the sand looks the same from the road.</p>
<p>Broward is also on FWC's early turtle calendar. Nesting season starts March 1 in Brevard through Broward counties and runs through October 31. If you visit between March and October, expect marked nests on sandy Atlantic beaches and leave the markers alone. The <a href="/guides/sea-turtle-nesting-season/">nesting guide</a> has the FWC dates.</p>
<p>The park page is the source for the space count and the wheelchair. We do not add a lifeguard hour the page does not print. City ocean rescue rules can differ from a state park page. Read both if you are swimming off the Fort Lauderdale sand rather than only walking the park trails.</p>
<p>Nearby Atlantic pages in this guide include <a href="/beaches/macarthur-beach/">MacArthur Beach</a> to the north and the Miami-Dade parks to the south. Open the beach page, then the agency link, before you treat 252 spaces as a promise on a holiday morning.</p>
"""),
"charlotte": ("gulf", """
<p>Charlotte County in this guide is two state parks that do not work the same way. <a href="/beaches/stump-pass/">Stump Pass</a> is the drive up beach the park page ties to winter shelling, with free wheelchairs and no lifeguards. <a href="/beaches/don-pedro/">Don Pedro Island</a> is the boat beach. The park page says the Gulf sand is accessible only by private boat. The land base has parking and does not offer swimming.</p>
<p>That land base line is the mistake to avoid. A parking pin on the mainland is not a swim. If you do not have a boat, Stump Pass is the Charlotte beach in this guide that you can drive to. If you do have a boat, Don Pedro is a mile of Gulf beach a short walk from the bay dock, with pets kept off the sand.</p>
<p>Charlotte follows FWC's May 1 turtle season start, not the March 1 start used farther up the Atlantic. From May through October, leave marked nests alone. Shelling on these pages follows the park wording plus the FWC live shell rules on the <a href="/guides/best-shelling/">shelling guide</a>.</p>
<p>Lee County sits next door, with Lovers Key, Gasparilla Island, and boat only Cayo Costa. Do not mix a Charlotte land base with a Lee island ferry. Each park page names its own way in.</p>
"""),
"collier": ("gulf", """
<p>Collier County in this guide is <a href="/beaches/delnor-wiggins/">Delnor Wiggins Pass State Park</a>. The park page credits the beach with some of the best Gulf shelling, names four beach lots, and lists both manual and electric beach wheelchairs. That is a drive up park, not a ferry island.</p>
<p>The useful questions are the lot, the chair, and the shell rule. The park page is the source for all three. Live shells are a separate FWC question, and Collier is not under the Lee County live shell ban. Still read the park page. Many state parks ban taking live shells even when FWC's county rule is looser.</p>
<p>Collier is on the May 1 turtle season start. From May through October, marked nests stay marked. Pair a shell walk with low tide if the park page says that is when more beach is exposed. We do not post today's tide.</p>
<p>If the Delnor lots are the constraint, have a second Gulf beach in mind before you leave. Lee County's <a href="/beaches/lovers-key/">Lovers Key</a> is the next state park north in this guide, and its page warns that the lot fills on busy weekends.</p>
"""),
"duval": ("atlantic", """
<p>Duval County in this guide is two Talbot island parks. <a href="/beaches/little-talbot/">Little Talbot Island</a> is the barrier island park with shelling, fossil shark teeth on the park's own list, two beach wheelchairs, and no lifeguards. <a href="/beaches/big-talbot/">Big Talbot Island</a> is the park behind Boneyard Beach, where the page describes salt bleached fallen trees and black rock like outcroppings. Collecting the driftwood is prohibited.</p>
<p>These are not interchangeable. Little Talbot is the swim and shell park. Big Talbot is the shoreline walk where the wood stays where it fell. The Big Talbot parking section says the lots are 3 dollars per vehicle, and the picnicking section says the wayside picnic area at the south end has no entry fee. That split is easy to miss if you only read one heading.</p>
<p>Neither park page is a lifeguard promise. Treat the water as unguarded unless a sign that day says otherwise. Duval follows the May 1 turtle season start. Nassau County's <a href="/beaches/amelia-island/">Amelia Island State Park</a> is the next Atlantic park north in this guide, and its page is the one that talks about bringing a horse onto the beach.</p>
<p>For fees across state parks, use the <a href="/guides/free-parking/">free parking guide</a>. For shell rules, use the <a href="/guides/best-shelling/">shelling guide</a>. The Talbot pages stay the source for teeth, wheelchairs, and the driftwood ban.</p>
"""),
"escambia": ("panhandle", """
<p>Escambia County in this guide is two state parks that face different water. <a href="/beaches/perdido-key/">Perdido Key</a> is the Gulf beach the park page ties to winter shelling, with chairs requested through Big Lagoon. <a href="/beaches/big-lagoon/">Big Lagoon</a> is the Pensacola park the page is careful to call an Intracoastal beach, not a Gulf beach.</p>
<p>That water line matters if someone in the group wants Gulf surf or a Gulf sunset. Big Lagoon can still be the right park for a calmer shore, a wheelchair, and a published fee. The hours page lists 6 dollars per vehicle for two to eight people, 4 dollars for a single occupant vehicle, and 2 dollars for a pedestrian, a bicyclist, or an extra passenger. A boat launch has its own prices. The experiences page names the lots and does not print the price. Read the hours page for the dollar amounts.</p>
<p>Perdido Key's page does not send you to a Gulf pavilion with a printed lifeguard clock. Confirm chairs through the channel the park names. Do not assume Big Lagoon's Intracoastal shore is a substitute for Perdido's Gulf beach, or the reverse.</p>
<p>Walton and Okaloosa parks sit east along the Panhandle. If the trip is about white sand and a state park lot, compare <a href="/beaches/henderson-beach/">Henderson Beach</a> and <a href="/beaches/grayton-beach/">Grayton Beach</a> on their own pages. Escambia stays the split between a Gulf key and an Intracoastal lagoon.</p>
"""),
"franklin": ("panhandle", """
<p>Franklin County in this guide is St. George Island and the two Bald Point beaches. <a href="/beaches/st-george-island/">St. George Island State Park</a> is the long Gulf park, with 9 miles of beach in the description, mats at named accesses, and several kinds of beach chair. <a href="/beaches/bald-point-sunrise/">Sunrise Beach</a> and <a href="/beaches/bald-point-north/">North End Beach</a> are the two named Bald Point swims, each with a mat on the park page.</p>
<p>Pick by the access need first. If someone needs a mat or a chair, these Franklin pages are among the more specific Panhandle pages in the guide. If someone wants a short walk from a lot, Bald Point is the smaller pair. If someone wants miles of park beach, St. George is the page that prints the 9 mile description.</p>
<p>The park pages say there are no lifeguards. Treat the water as unguarded. Franklin follows the May 1 turtle season start. Shelling is on the St. George page. Read the live shell ban on that page before you pocket anything.</p>
<p>Bay County parks sit west, including St. Andrews and the Shell Island ferry. Franklin is the quieter Forgotten Coast pair in this guide. Open the beach page for the mat locations rather than assuming every access has one.</p>
"""),
"hillsborough": ("boat", """
<p>Hillsborough County in this guide is one island: <a href="/beaches/egmont-key/">Egmont Key State Park</a>. The park page says the island is accessible only by boat, including the ferry from Fort De Soto. There is no car lot. There are no restrooms. There are no lifeguards. Pets are not allowed.</p>
<p>That list is the whole planning problem. If someone needs a toilet, use Fort De Soto before you board. If someone wants to bring a dog, Egmont is the wrong island. If someone wants a guarded swim, this page will not give you one.</p>
<p>What the island does offer, on the park page, is shelling with a live shell ban, swimming at your own risk, and the Fort Dade paths. The south end is closed as a shorebird refuge. Pinellas County is the usual mainland start because Fort De Soto sits there, but the park itself is listed under Hillsborough in this guide.</p>
<p>Read the <a href="/guides/boat-only-florida-beaches/">boat only guide</a> before you treat Egmont as a backup for a full Fort De Soto lot. A ferry day is a different day. Confirm the ferry clock on the park pages the morning you go.</p>
"""),
"indian-river": ("atlantic", """
<p>Indian River County in this guide is <a href="/beaches/sebastian-inlet/">Sebastian Inlet State Park</a>. The park page describes a protected cove it recommends for children, plus surf, beachcombing, and no lifeguards. The inlet is the reason the water is not one uniform swim.</p>
<p>Indian River is on FWC's early turtle calendar. Nesting season starts March 1 in Brevard through Broward and runs through October 31. A March or April visit here is already inside that season. Leave marked nests alone. The <a href="/guides/sea-turtle-nesting-season/">nesting guide</a> cites the FWC page.</p>
<p>No lifeguards means the cove note is not a staffing promise. Read the flag. Keep children in the area the park describes, and still treat the inlet with the caution an inlet deserves. We do not post today's surf.</p>
<p>St. Lucie County's <a href="/beaches/fort-pierce-inlet/">Fort Pierce Inlet</a> is the next inlet park south in this guide. Compare the two pages for wheelchairs, shells, and snorkeling notes rather than assuming every inlet park publishes the same list.</p>
"""),
"lee": ("shell", """
<p>Lee County in this guide is three state parks with three different ways in. <a href="/beaches/lovers-key/">Lovers Key</a> is the drive up park that calls its beach some of the best shelling on that coast and warns the lot fills on busy weekends. <a href="/beaches/gasparilla-island/">Gasparilla Island</a> is the Boca Grande Gulf beach with winter shelling and several named lots. <a href="/beaches/cayo-costa/">Cayo Costa</a> is the boat island, with nearly 9.5 miles of Gulf beach on the park page and no bridge.</p>
<p>Lee County also has a stricter live shell rule. FWC says that in Lee County you may not harvest or possess a shell that contains a live organism, with stated exceptions for oysters, hard clams, sunray venus clams, and coquinas. Empty shells are a different question. The park pages still add their own live shell bans. Read both.</p>
<p>If the lot filling at Lovers Key is the risk, Gasparilla's named lots are the other drive up option in this county set. Cayo Costa is not a backup for a full Lovers Key lot unless you already have a boat. The park page says boaters may visit from 8 a.m. to sunset.</p>
<p>Cayo Costa also prints a May through October turtle nesting line. Lee follows the May 1 start. For the boat packing list, use the <a href="/guides/boat-only-florida-beaches/">boat only guide</a>.</p>
"""),
"manatee": ("gulf", """
<p>Manatee County in this guide is three Anna Maria Island beaches the county lifeguard page names together: <a href="/beaches/coquina-beach/">Coquina Beach</a>, <a href="/beaches/manatee-public-beach/">Manatee Public Beach</a>, and <a href="/beaches/cortez-beach/">Cortez Beach</a>. The county says those three are the only county beaches with professional lifeguard and medical rescue services.</p>
<p>Manatee Public Beach is the page with the clearest clock: lifeguards 365 days a year, 9 a.m. to 5 p.m. from Labor Day through Memorial Day, and 9 a.m. to 7 p.m. in summer. Coquina lists a lifeguard station, beach wheelchairs, and a playground. Cortez is named as guarded, and that page is quieter about the lot and the wheelchair. Do not copy Manatee Public's clock onto Cortez unless the county page prints it.</p>
<p>The lifeguard page says dogs are not allowed on the beaches. Manatee County also has a live shell limit: FWC says you may not harvest or possess more than two shells containing live organisms of any single species per day, with stated exceptions, and the count includes sand dollars and starfish.</p>
<p>Sarasota County sits south, with a different guard clock and a different free parking sentence. Do not assume Anna Maria and Siesta share a rule. Open the Manatee beach page, then the county link.</p>
"""),
"miami-dade": ("atlantic", """
<p>Miami-Dade County in this guide is two Key Biscayne parks. <a href="/beaches/crandon-park/">Crandon Park</a> is the county beach with a published parking price, a large lot, and beach wheelchairs. <a href="/beaches/bill-baggs/">Bill Baggs Cape Florida</a> is the state park with swimming chairs, beach chairs, and a mat at access 6.</p>
<p>The parking split is the first decision. Crandon prints a county price. Bill Baggs is a state park admission. Neither page is a free Sarasota style lot. If you need a mat, Bill Baggs names access 6. If you need the county beach wheelchairs, Crandon is the page that lists them.</p>
<p>Miami-Dade follows the May 1 turtle season start, not the March 1 start used in Broward just to the north. A March visit in Broward is already nesting season. The same week in Miami-Dade is still before the May 1 start under the FWC county rule. Check the county, not the metro area.</p>
<p>Neither page should be read as a promise about today's surf. Use the flag and the live water quality map. For Atlantic context, see the <a href="/regions/atlantic/">Atlantic hub</a>.</p>
"""),
"monroe": ("keys", """
<p>Monroe County in this guide is the Keys state park set. Bahia Honda has three named shores: <a href="/beaches/bahia-honda-loggerhead/">Loggerhead</a> faces the Atlantic with shallow water, <a href="/beaches/bahia-honda-calusa/">Calusa</a> faces Florida Bay, and <a href="/beaches/bahia-honda-sandspur/">Sandspur</a> faces the Atlantic with parking along the beach. <a href="/beaches/fort-zachary-taylor/">Fort Zachary Taylor</a> is the Key West park the page calls the best swimming on the island, with a rocky bottom and snorkeling from shore. <a href="/beaches/pennekamp-cannon/">Cannon Beach</a> is the Pennekamp snorkel beach. <a href="/beaches/pennekamp-far/">Far Beach</a> is the other Pennekamp shore, described for swimming and sitting rather than as the artifact snorkel spot. <a href="/beaches/curry-hammock/">Curry Hammock</a> and <a href="/beaches/long-key/">Long Key</a> cover Marathon and the Middle Keys.</p>
<p>The Keys mistake is treating every beach as a sand swim. Fort Zachary Taylor's page warns of a rocky bottom. Cannon Beach is the snorkel page. Calusa faces the bay, so the sunset and the wind are not the same as Sandspur. Read the named shore, not only the park name.</p>
<p>Most of these pages say there are no lifeguards. Long Key lists a beach wheelchair. Curry Hammock's page says the lot closes when it is full. That fill line is rarer than a silent parking note, so take it seriously on a busy day.</p>
<p>Monroe is discussed in FWC's beach cleaning rules alongside the turtle season. Cayo Costa's May through October line is a Gulf park note, not a Keys substitute. Read the Monroe park page for the beach you chose. For snorkeling, use the <a href="/guides/best-for-snorkeling/">shore snorkeling guide</a>.</p>
"""),
"nassau": ("atlantic", """
<p>Nassau County in this guide is <a href="/beaches/amelia-island/">Amelia Island State Park</a>. The park page says visitors may bring their own horse onto the beach, and it calls that one of the few Florida beaches where that is allowed. A rider has to contact the ranger station ahead, and daily capacity limits may apply.</p>
<p>That horse rule is the reason this page exists. It is not a general dog beach, and it is not a lifeguard beach on the park page. If you are not bringing a horse, you still use the same park page for parking, swimming, and access. Do not import a Duval rule from Little Talbot just because the counties touch.</p>
<p>Nassau follows the May 1 turtle season start. Seasonal shorebird closures on the park page, especially at the southern point from March through September, can matter more than the horse sentence on a spring walk. Read both notes.</p>
<p>Duval's Talbot parks are the next Atlantic pages south in this guide. Amelia is the Nassau park. Keep the horse contact step on this page, not on a Talbot page.</p>
"""),
"okaloosa": ("panhandle", """
<p>Okaloosa County in this guide is <a href="/beaches/henderson-beach/">Henderson Beach State Park</a> in Destin. The park page lists 422 day use spaces, a beach wheelchair, and a line about sunset. The hours page lists 6 dollars per vehicle for two to eight people, 4 dollars for a single occupant vehicle, and 2 dollars for a pedestrian, a bicyclist, or an extra passenger.</p>
<p>The space count is useful and still not a fill time. 422 spaces can fill. The page does not say what clock time that happens. Have a second Panhandle park in mind, such as <a href="/beaches/grayton-beach/">Grayton Beach</a> in Walton County, before you treat Henderson as the only Destin option.</p>
<p>The experiences page is the source for the wheelchair and the sunset mention. The hours page is the source for the dollar amounts. If you only open one of those pages, you can miss the fee or miss the space count.</p>
<p>Okaloosa follows the May 1 turtle season start. Pets are not a beach right on the Henderson page we cite. Confirm the park pet rule before you bring a dog. For Panhandle context, see the <a href="/regions/panhandle/">Panhandle hub</a>.</p>
"""),
"palm-beach": ("atlantic", """
<p>Palm Beach County in this guide is <a href="/beaches/macarthur-beach/">John D. MacArthur Beach State Park</a>. The park page describes nearly two miles of Atlantic beach, three free wheelchairs, and shelling. That is a state park visit, not a municipal lot on A1A.</p>
<p>Palm Beach is on FWC's early turtle calendar. Nesting season starts March 1 and runs through October 31. A spring break trip here is already inside that season. Leave marked nests and survey stakes alone. Lighting rules matter if you stay on the beachfront. The <a href="/guides/sea-turtle-nesting-season/">nesting guide</a> cites FWC.</p>
<p>The wheelchair line is specific: three free chairs. Ask the park rather than assuming a chair is waiting at the sand. Shelling is on the park's own list. Live shells still follow FWC and the park ban.</p>
<p>Broward's Hugh Taylor Birch sits south. St. Lucie's Fort Pierce Inlet sits north. Compare wheelchair and lifeguard lines on those pages rather than treating the southeast Atlantic as one rule.</p>
"""),
"pinellas": ("gulf", """
<p>Pinellas County in this guide is four different trips. <a href="/beaches/fort-de-soto/">Fort De Soto</a> is the county park with miles of Gulf beach, two swim centers, a printed parking fee, and the designated dog beach. <a href="/beaches/sand-key/">Sand Key</a> is the Clearwater county beach with paid parking and seasonal lifeguards. <a href="/beaches/honeymoon-island/">Honeymoon Island</a> is the state park with a named pet beach, shelling on the north spit, and free beach wheelchairs. <a href="/beaches/caladesi-island/">Caladesi</a> is the ferry island from Honeymoon, with shelling and no pets on the beach or the ferry.</p>
<p>The dog split is the one people miss. Fort De Soto's dog beach is a designated area, not the whole park. Sand Key has a dog park that is not the beach. Honeymoon's pet beach is separate from the main swim. Caladesi says pets are not allowed on the ferry. Read the page that matches the sand you will actually stand on.</p>
<p>Parking is not free in the Sarasota sense. Fort De Soto prints 6 dollars. Sand Key says hourly and daily rates apply and does not print the dollar amount on the page we cite. State park fees are a third system. The <a href="/guides/free-parking/">free parking guide</a> keeps those apart.</p>
<p>Fort De Soto is also the ferry start for Egmont Key, which this guide lists under Hillsborough. A full Fort De Soto lot does not become an Egmont day unless you already planned the boat. Pinellas lifeguards at Fort De Soto and Sand Key are seasonal, April to September on the county notice. A December swim there is unguarded.</p>
"""),
"st-johns": ("atlantic", """
<p>St. Johns County in this guide is two state parks. <a href="/beaches/anastasia/">Anastasia</a> has four miles of beach, a fee that covers 350 spaces, a Mobi-Mat, and lifeguards only from Memorial Day through Labor Day. <a href="/beaches/north-peninsula/">North Peninsula</a> has 2.5 miles of beach, shelling, surfing, and no lifeguard.</p>
<p>The lifeguard window is the planning fact. A July swim at Anastasia can be guarded in the designated area. A December swim is not. North Peninsula does not offer that summer window on the page we cite. If a guarded swim is the constraint, Anastasia in summer is the St. Johns page that matches. If a quieter shell or surf walk is the constraint, North Peninsula is the other page.</p>
<p>Anastasia's hours page lists 8 dollars per vehicle for up to eight people, 4 dollars for a single occupant vehicle, and 2 dollars for a pedestrian, a bicyclist, or an extra passenger. That is admission, not a free lot. North Peninsula is a separate park page. Do not assume the same fee without reading it.</p>
<p>St. Johns follows the May 1 turtle season start. Duval's Talbot parks sit north. For fees, use the <a href="/guides/free-parking/">free parking guide</a>. For the summer guard window, read the Anastasia page rather than a county tourism headline.</p>
"""),
"st-lucie": ("atlantic", """
<p>St. Lucie County in this guide is <a href="/beaches/fort-pierce-inlet/">Fort Pierce Inlet State Park</a>. The park page describes a firm bottom, shells, snorkeling, and a free wheelchair you request at the gate. No lifeguards are listed.</p>
<p>St. Lucie is on FWC's March 1 turtle season start. From March through October, marked nests are part of the beach. The inlet is also a different swim from a straight open beach. Read the flag and the park page. We do not post today's inlet current.</p>
<p>The wheelchair line is a request at the gate, not a chair sitting unattended on the sand. If someone needs the chair, that request is the first stop. Shelling is on the park page. Live shells still follow FWC and any park ban.</p>
<p>Indian River's Sebastian Inlet is the next inlet park north in this guide. Compare the cove note at Sebastian with the firm bottom note at Fort Pierce. They are not the same beach with a different name.</p>
"""),
"walton": ("panhandle", """
<p>Walton County in this guide is three state parks on the same stretch of coast. <a href="/beaches/grayton-beach/">Grayton Beach</a> has a mile of beach, beach mats, a wheelchair you arrange ahead, and no lifeguards. <a href="/beaches/topsail-hill/">Topsail Hill</a> has 3.2 miles of beach, a tram, and beach wheelchairs. The Topsail page talks about sea beans, not shells. <a href="/beaches/deer-lake/">Deer Lake</a> is the smaller park: a half mile of beach, a boardwalk, shells mentioned, and no lifeguards.</p>
<p>Pick by distance and access. Deer Lake is the short beach. Grayton is the mile with mats. Topsail is the longer preserve with a tram. If someone needs a wheelchair, Grayton wants you to arrange it ahead, and Topsail lists chairs on the park page. Do not assume the chair is waiting at the boardwalk.</p>
<p>None of these three pages is a lifeguard promise. Walton follows the May 1 turtle season start. Shelling is on the Deer Lake page. Topsail's sea bean line is not a shelling report. The <a href="/guides/best-shelling/">shelling guide</a> only lists parks whose pages mention shells.</p>
<p>Henderson Beach in Okaloosa is the next state park east in this guide, with a printed space count and a printed fee. Walton pages stay the source for mats, the tram, and the half mile at Deer Lake.</p>
"""),
}

REGIONS = {
"regions/index.html": ("gulf", """
<p>Florida does not have one beach season or one parking rule. The Gulf Coast in this guide runs from Pasco and Pinellas through Sarasota to Collier, with free county lots in some places and state park fees in others. The Atlantic pages face east, from Nassau and Duval down to Miami-Dade, with inlet parks and a March 1 turtle season start in several southeast counties. The Panhandle pages are mostly state parks on white sand, plus Big Lagoon on the Intracoastal. The Keys pages are state park shores that face the Atlantic, Florida Bay, or both.</p>
<p>Open the coast that matches the trip, then the county, then the beach. A dog that is legal at Fort De Soto is not legal on Siesta Beach. A car that can park at Henderson Beach cannot park on Cayo Costa. A guarded swim that exists at Manatee Public Beach in January does not exist at Anastasia in January.</p>
<p>The four region pages below are the maps. The guides cover the constraints that cross county lines: <a href="/guides/free-parking/">parking</a>, <a href="/guides/best-for-dogs/">dogs</a>, <a href="/guides/boat-only-florida-beaches/">boat only islands</a>, and <a href="/guides/sea-turtle-nesting-season/">turtle nesting season</a>.</p>
"""),
"regions/atlantic/index.html": ("atlantic", """
<p>Atlantic beaches in this guide run from Amelia Island in Nassau County to Bill Baggs on Key Biscayne. The water is to the east, so sunrise is the light over the ocean and sunset is usually behind you. Surf and inlets show up more often than on the Gulf pages. Sebastian Inlet and Fort Pierce Inlet are the two inlet parks. Anastasia is the St. Johns park with a summer lifeguard window and a printed admission fee.</p>
<p>Turtle season is not the same date on every Atlantic county. FWC says nesting starts March 1 in Brevard through Broward, which includes Indian River, St. Lucie, Palm Beach, and Broward pages in this guide. Nassau, Duval, St. Johns, and Miami-Dade follow the May 1 start. A March trip to MacArthur Beach is already nesting season. A March trip to Little Talbot is not, under that county rule.</p>
<p>Parking is usually a state park admission or a county fee, not the Sarasota free lot sentence. Anastasia prints 8 dollars a vehicle. Big Talbot prints 3 dollars, with a wayside picnic area that has no entry fee. Crandon prints a county price. Read the beach page for the fee the agency actually printed.</p>
<p>Start with the county that matches the town, then the beach. The <a href="/guides/sea-turtle-nesting-season/">nesting guide</a> and the <a href="/guides/beach-flag-colors/">flag guide</a> cover the two signs that change a swim day.</p>
"""),
"regions/panhandle/index.html": ("panhandle", """
<p>Panhandle beaches in this guide are mostly Florida State Parks from Franklin County to Escambia County. The sand is the white quartz people picture, and the park pages are the source for mats, chairs, and fees. Big Lagoon is the exception the park itself flags: it is an Intracoastal beach, not a Gulf beach. If the trip is about Gulf water, Perdido Key is the Escambia Gulf page.</p>
<p>Fees show up more often here than on the Sarasota county pages. Henderson Beach and Big Lagoon print vehicle prices on their hours pages. Other park experiences pages stay silent on the day use fee, and we leave those silent. Shell Island is the boat exception, reached from St. Andrews.</p>
<p>Lifeguards are scarce on these park pages. Grayton, Deer Lake, Camp Helen, Perdido Key, and Big Lagoon say there are none, or the page does not promise them. Treat a Panhandle swim as unguarded unless the park page or the stand says otherwise that day.</p>
<p>Walton County is the three park cluster: Grayton, Topsail, and Deer Lake. Bay County is St. Andrews, Shell Island, and Camp Helen. Franklin is St. George and Bald Point. Open the county, then the park page. For boat access, use the <a href="/guides/boat-only-florida-beaches/">boat only guide</a>.</p>
"""),
"regions/keys/index.html": ("keys", """
<p>Keys beaches in this guide are Florida State Parks from Key Largo to Key West. The first question is which water the named shore faces. At Bahia Honda, Loggerhead and Sandspur face the Atlantic, and Calusa faces Florida Bay. A bay shore and an ocean shore are not the same wind, the same bottom, or the same evening light.</p>
<p>The second question is the bottom. Fort Zachary Taylor's page talks about snorkeling from shore and a rocky bottom. Cannon Beach at Pennekamp is the artifact snorkel page. Far Beach is the other Pennekamp shore, described for swimming and sitting. If someone expects a soft Gulf sand walk, read the park page before you promise it.</p>
<p>Most Keys pages in this guide say there are no lifeguards. Curry Hammock's page says the lot closes when it is full. Long Key lists a beach wheelchair. Those three lines change a day more than a ranking does.</p>
<p>Monroe County is the only county hub for this region. Open the named beach, not only the park. Bahia Honda is three pages here because the park page treats the shores as different places. For snorkeling notes, use the <a href="/guides/best-for-snorkeling/">shore snorkeling guide</a>.</p>
"""),
}


def inject(path, html_insert):
    fp = ROOT / path
    text = fp.read_text(encoding="utf-8")
    text = text.replace('content="noindex, follow"', 'content="index, follow, max-image-preview:large"')
    text = re.sub(r'Last verified [^<]+', 'Last verified 21 Dec 2026', text, count=1)
    # Insert after the answer paragraph if present, else after byline.
    if 'class="answer"' in text:
        text = re.sub(r'(<p class="answer">.*?</p>)', r'\1' + html_insert, text, count=1, flags=re.S)
    else:
        text = re.sub(r'(<p class="byline">.*?</p>)', r'\1' + html_insert, text, count=1, flags=re.S)
    # Drop the stamped one question FAQ on county pages.
    text = re.sub(r'<section class="faq".*?</section>', '', text, count=1, flags=re.S)
    text = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>', '', text, count=1)
    fp.write_text(text, encoding="utf-8")


def main():
    for slug, (figkey, body) in COUNTIES.items():
        inject(f"counties/{slug}/index.html", fig(figkey) + body)
    for path, (figkey, body) in REGIONS.items():
        inject(path, fig(figkey) + body)
    print("expanded", len(COUNTIES), "counties and", len(REGIONS), "region pages")

if __name__ == "__main__":
    main()
