# -*- coding: utf-8 -*-
# Content for the 10 destination guides. Citations like [3] point at the guide's own SOURCES list.
# Last fact-check pass: Dec 14, 2026.
CHECKED = "December 14, 2026"

S_SCOTUS = ("SCOTUSblog: Supreme Court declines to hear case on constitutionality of same-sex marriage (Nov. 10, 2025)", "https://www.scotusblog.com/2025/11/supreme-court-declines-to-hear-case-on-constitutionality-of-same-sex-marriage/")
def S_MAP(code, name):
    return ("Movement Advancement Project, Equality Profile: %s (data as of Dec. 14, 2026)" % name, "https://mapresearch.org/equality-profiles/%s/" % code)

GUIDES = []

GUIDES.append(dict(
 slug="palm-springs", name="Palm Springs", place="California", region="US", g1="#d9822b", g2="#c8432c",
 q="Palm Springs, California", iata="PSP",
 tagline="A desert resort town where LGBTQ visitors are the default, not the exception.",
 blurb="Pools, resorts, and a walkable gay nightlife district.",
 ratings=dict(overall=5.0, legal=5, community=5, practical=5),
 why_rating="California protects LGBTQ people by statewide law, the city scores a perfect 100 on HRC's Municipal Equality Index, and LGBTQ residents hold civic power here. The only real hazard is the summer heat.",
 why=[
  "Palm Springs elected the first all-LGBTQ city council in the United States in 2017 [4]. The city also earned a perfect 100 on the Human Rights Campaign's 2025 Municipal Equality Index, which scores city laws, policies, and services [3].",
  "For visitors that shows up as a compact, easy trip: the Arenas District in downtown Palm Springs is the center of the LGBTQ nightlife scene [5], and a cluster of resorts for gay men sits along Warm Sands and nearby streets [6]. Many of those men's resorts are clothing-optional, so read each resort's policy before you book [7].",
 ],
 legal=[
  "Same-sex marriage is legal in every state, and in November 2025 the Supreme Court declined to take up a petition asking it to revisit the landmark marriage ruling [2].",
  "California law bars discrimination based on sexual orientation and gender identity in employment, housing, public accommodations, and credit, according to the Movement Advancement Project [1].",
  "Since a June 2020 Supreme Court ruling, people in every state can seek recourse for employment discrimination based on sexual orientation or gender identity through federal channels [1].",
 ],
 tips=[
  "Summer is the real safety issue. July highs average near 108 degrees F [9], so plan pool time, water, and indoor breaks.",
  "Pride celebrations take place in the fall [10]. Book rooms early for that weekend.",
  "Resort and bar culture here is open, but standard city habits still apply: arrange a rideshare or taxi after late nights and share your plans with a friend.",
 ],
 trans="California's statewide protections cover gender identity in the same areas as sexual orientation [1]. We did not find a specific source on trans-focused resources in Palm Springs, so we do not make claims about them here.",
 best_time="February to April and October to November are the comfortable months, with average highs around 73 to 91 degrees F [8]. Summer is very hot [9].",
 hoods=[
  ("Arenas District","The downtown entertainment district just off Indian Canyon Drive, and the heart of the LGBTQ scene [5]."),
  ("Warm Sands","A cluster of gay men's resorts along Warm Sands and nearby Grenfall, within walking distance of downtown [6]."),
 ],
 transport=dict(
  flights=("best","Palm Springs International Airport (PSP) has commercial service. Los Angeles-area airports are also an option if fares are better, but then you add a drive or a connecting bus."),
  bus=("works","Amtrak Thruway connection buses serve Palm Springs from the Southern California rail network [11], and several intercity bus companies run to the Coachella Valley. Check current schedules."),
  train=("limited","There is no train station in Palm Springs itself. Amtrak's route to the area is a Thruway bus connection from a rail station [11]."),
  cruise=("no","Not realistic. Palm Springs is inland, and the nearest cruise ports are on the Pacific coast, a long drive away."),
 ),
 slots=dict(stays=["booking","expedia"], flights=["flights"], ground=["busbud","amtrak"], extra=["viator"]),
 sources=[
  S_MAP("ca","California"), S_SCOTUS,
  ("City of Palm Springs: Palm Springs earns perfect score on 2025 Municipal Equality Index (Nov. 20, 2025)","https://www.palmspringsca.gov/Home/Components/News/News/8560/23?lv=true&npage=8&arch=1"),
  ("Los Angeles Times: Palm Springs elects an all-LGBTQ City Council (Nov. 15, 2017)","https://www.latimes.com/politics/la-me-palm-springs-lgbt-council-20171115-story.html"),
  ("Visit Greater Palm Springs: Arenas District","https://www.visitgreaterpalmsprings.com/lgbtq/nightlife-and-dining/arenas-district/"),
  ("GayCities: LGBTQ+ things to do in Warm Sands, Palm Springs","https://palmsprings.gaycities.com/neighborhoods/warm-sands"),
  ("Out x Out: Gay resorts in Palm Springs","https://outxout.com/blog/gay-resorts-palm-springs"),
  ("Sunny Days Go: Best time to visit Palm Springs","https://sunnydaysgo.com/best-time-to-visit/palm-springs/"),
  ("Climate-Zone: Palm Springs climate","https://www.climate-zone.com/climate/us/palm-springs"),
  ("Windy City Times: Palm Springs beckons LGBTQ+ travelers with Pride celebrations (Aug. 24, 2026)","https://windycitytimes.com/2026/08/24/a-fall-desert-adventure-palm-springs-beckons-lgbtq-travelers-with-pride-celebrations-and-more/"),
  ("Pacific Surfliner: Catch an Amtrak bus to Palm Springs","https://www.pacificsurfliner.com/connectionbus/palm-springs/"),
 ],
))

GUIDES.append(dict(
 slug="fort-lauderdale", name="Fort Lauderdale", place="Florida", region="US", g1="#1ea0b5", g2="#2a5db0",
 q="Fort Lauderdale, Florida", iata="FLL",
 tagline="Beaches, boats, and Wilton Manors next door, with a patchwork of state laws.",
 blurb="Beach days plus the Wilton Manors scene, with local rules that matter.",
 ratings=dict(overall=3.5, legal=3, community=5, practical=4),
 why_rating="Wilton Manors gives the area one of the most visible LGBTQ scenes in the South. But Florida has no full statewide LGBTQ nondiscrimination law, so protection depends on county and city ordinances, and state law restricts some facility access for transgender people.",
 why=[
  "Greater Fort Lauderdale is a beach-and-boating city with a big LGBTQ presence. The adjacent city of Wilton Manors, centered on Wilton Drive, is described by Thrillist as Florida's most LGBTQ+-friendly town [5].",
  "It is also one of the easiest big trips to build without a car: flights, a fast regional train, Amtrak, and a major cruise port are all close together [7][8].",
 ],
 legal=[
  "Same-sex marriage is legal in every state, and in November 2025 the Supreme Court declined to take up a petition asking it to revisit the landmark marriage ruling [2].",
  "Florida does not have a full statewide law protecting people from discrimination based on sexual orientation or gender identity. The state's own human relations commission says that the \"sex\" category in the state public accommodations law does not include sexual orientation or gender identity [4]. The Movement Advancement Project gives Florida only partial credit, based on local ordinances [1].",
  "Broward County, where Fort Lauderdale sits, has a local ordinance covering public accommodations that includes sexual orientation and gender identity or expression, with an exemption for religious organizations [3].",
  "Since a June 2020 Supreme Court ruling, people in every state can seek recourse for employment discrimination based on sexual orientation or gender identity through federal channels [1].",
 ],
 tips=[
  "Hurricane season runs June 1 to November 30 [6]. Buy flexible bookings and check forecasts.",
  "Because protections are local, a trip outside Broward County can be a different legal picture. Check the rules for any other city you plan to visit.",
  "Wilton Manors and the beach areas are easy to move between by rideshare. Plan your return trip before a late night.",
 ],
 trans="The Movement Advancement Project lists a Florida law that bars transgender people from using publicly owned restrooms and facilities that match their gender identity [1]. Trans and nonbinary travelers should read the current rules before they go and plan restroom stops accordingly.",
 best_time="The drier, milder months run roughly November to April. Summer is hot and humid, and hurricane season runs June 1 to November 30 [6].",
 hoods=[
  ("Wilton Manors","A separate small city next door, centered on Wilton Drive, known as the area's LGBTQ hub [5]."),
  ("Downtown Fort Lauderdale","Home to Brightline's Fort Lauderdale station, which makes it a practical base if you arrive by train [7]."),
 ],
 transport=dict(
  flights=("best","Fort Lauderdale-Hollywood International (FLL) is the main airport and often has competitive fares. Miami International is the other nearby option."),
  bus=("works","Intercity buses serve South Florida. They are usually the cheapest option and the slowest. Compare operators and pick-up points."),
  train=("works","Brightline connects Miami, Fort Lauderdale, West Palm Beach, and Orlando [7]. Amtrak's Silver Meteor, which runs between New York and Miami, stops in Fort Lauderdale [8]."),
  cruise=("best","Port Everglades is the local cruise port, and Brightline is a popular way to reach cruise terminals from Miami or Orlando [7]. Remember that a cruise is a vacation in itself, not a fast way to get here."),
 ),
 slots=dict(stays=["booking","expedia"], flights=["flights"], ground=["busbud","amtrak"], extra=["cruise","viator"]),
 sources=[
  S_MAP("fl","Florida"), S_SCOTUS,
  ("Broward County Code of Ordinances, Chapter 16 1/2, Sec. 16 1/2-34 and 34.1 (public accommodations)","https://broward.elaws.us/code/coor_ch16%C2%BD_artiii_div2_sec16%C2%BD-34.1"),
  ("Florida Commission on Human Relations: Public accommodations complaint","https://fchr.myflorida.com/public-accommodations-complaint"),
  ("Thrillist: Best things to do in Wilton Manors","https://www.thrillist.com/travel/miami/things-to-do-wilton-manors-florida"),
  ("Miami Herald: How to prepare for 2026 hurricane season","https://www.miamiherald.com/news/weather/hurricane/article315559337.html"),
  ("PTO Passport: Brightline train guide for cruises and Orlando","https://www.ptopassport.com/blog/brightline-train-cruise-orlando-guide"),
  ("Wikipedia: Fort Lauderdale station (Amtrak Silver Meteor, Brightline)","https://en.wikipedia.org/wiki/Fort_Lauderdale_station"),
 ],
))

GUIDES.append(dict(
 slug="provincetown", name="Provincetown", place="Massachusetts", region="US", g1="#2d6fa8", g2="#7a4fa8",
 q="Provincetown, Massachusetts", iata="PVC",
 tagline="The tip of Cape Cod, with a long LGBTQ summer tradition.",
 blurb="A walkable seaside town with a big summer calendar and a ferry ride in.",
 ratings=dict(overall=5.0, legal=5, community=5, practical=4),
 why_rating="Massachusetts has full statewide protections that voters upheld in 2018, and Provincetown is built around LGBTQ summer tourism. We dock a point from practical only because getting there is seasonal and takes a transfer.",
 why=[
  "Provincetown sits at the far tip of Cape Cod and has a long LGBTQ summer tradition. Summer highlights include Family Week, a weeklong gathering for LGBTQ+ parents and kids (held in July in 2026) [7], and the Provincetown Carnival in August, hosted by the Provincetown Business Guild (the 2026 edition, August 15 to 22, was the 48th) [6].",
  "The town is compact and walkable. Commercial Street, the town center, is where Carnival parades and most of the daily life happen [6].",
 ],
 legal=[
  "Same-sex marriage is legal in every state, and in November 2025 the Supreme Court declined to take up a petition asking it to revisit the landmark marriage ruling [2].",
  "Massachusetts law protects against discrimination based on sexual orientation and gender identity in employment, housing, public accommodations, and credit, according to the Movement Advancement Project [1].",
  "In November 2018 Massachusetts voters approved Question 3, upholding the state law that prohibits gender identity discrimination in public places [3].",
 ],
 tips=[
  "Most things here are seasonal. The Boston ferry operates on a limited-season schedule, and the 2026 season has ended. Its operator says the 2027 season starts on May 16 [4].",
  "In the off-season you can fly Cape Air from Boston or take a Peter Pan bus from the Boston airport [5].",
  "Summer weekends and Carnival week book far ahead. Reserve lodging early.",
 ],
 trans="Massachusetts's statewide protections cover gender identity, and voters upheld them in 2018 [1][3].",
 best_time="Summer is peak season, with Family Week in July and Carnival in August in 2026 [6][7]. Ferry service is seasonal, so spring and fall trips usually mean flying or driving [4][5].",
 hoods=[
  ("Commercial Street","The main street through the town center, where Carnival marches and most shops and bars are [6]."),
  ("MacMillan Pier","Where the Boston ferry lands in Provincetown [4]."),
 ],
 transport=dict(
  flights=("works","Cape Air flies between Boston and Provincetown, and it is the fast option in the off-season [5]. Most people fly into Boston Logan first."),
  bus=("works","A Peter Pan bus runs from the Boston airport to the Cape, and it is a standard off-season choice [5]. The drive from Boston is about two hours [8]."),
  train=("no","There is no passenger train to Provincetown. Take Amtrak to Boston, then continue by ferry, bus, or Cape Air."),
  cruise=("best","The Boston to Provincetown fast ferry takes about 90 minutes in season [4][8]. This is a ferry, not a cruise, and it runs seasonally."),
 ),
 slots=dict(stays=["booking","expedia"], flights=["flights"], ground=["busbud","amtrak"], extra=["ferry"]),
 sources=[
  S_MAP("ma","Massachusetts"), S_SCOTUS,
  ("Ballotpedia: Massachusetts Question 3, Gender Identity Anti-Discrimination Veto Referendum (2018)","https://ballotpedia.org/Massachusetts_Question_3,_Gender_Identity_Anti-Discrimination_Veto_Referendum_(2018)"),
  ("Bay State Cruise Company: Provincetown ferry schedules and tickets","https://baystatecruisecompany.com/schedule-fares/"),
  ("Boston Airport Wayfinder: Boston Logan to Provincetown","https://bostonairportwayfinder.com/boston-logan-to-provincetown/"),
  ("Meet Me at the Fair: Provincetown Carnival 2026","https://meetmeatthefair.com/events/provincetown-carnival/2026"),
  ("Wicked Local: Provincetown to host LGBTQ+ Family Week gathering (July 17, 2026)","https://www.wickedlocal.com/story/news/local/2026/07/17/provincetown-family-week-lgbtq-families-event-dates-activities-registration/90957165007/"),
  ("Provincetown Business Guild: How to get to Ptown","https://ptown.org/transportation/getting-here/"),
 ],
))

GUIDES.append(dict(
 slug="new-orleans", name="New Orleans", place="Louisiana", region="US", g1="#7a3f9d", g2="#d6452b",
 q="New Orleans, Louisiana", iata="MSY",
 tagline="Music, food, and the French Quarter, in a state with thin LGBTQ legal protection.",
 blurb="Southern Decadence and a legendary French Quarter, with local ordinances doing the legal work.",
 ratings=dict(overall=3.5, legal=3, community=4, practical=4),
 why_rating="The city's own ordinance covers public accommodations and the LGBTQ community is deeply rooted here, but Louisiana has no statewide LGBTQ nondiscrimination law, and state law restricts some facility access for transgender people.",
 why=[
  "New Orleans is a city that already runs on festivals, music, and nightlife, and it hosts Southern Decadence, an annual LGBTQ celebration around Labor Day weekend centered in and around the French Quarter. The 2026 festival was the 54th annual and ran September 3 to 7 [4][5].",
  "It is also one of the easier cities to reach without flying: Amtrak's City of New Orleans runs from Chicago, and the city is a cruise home port [6][7].",
 ],
 legal=[
  "Same-sex marriage is legal in every state, and in November 2025 the Supreme Court declined to take up a petition asking it to revisit the landmark marriage ruling [2].",
  "Louisiana has no statewide law protecting LGBTQ people from discrimination in employment, housing, or public accommodations, according to the Movement Advancement Project [1].",
  "New Orleans's city code makes it an unlawful discriminatory practice and a misdemeanor for a public accommodation to discriminate because of factors that include sexual orientation and gender identification [3].",
  "Since a June 2020 Supreme Court ruling, people in every state can seek recourse for employment discrimination based on sexual orientation or gender identity through federal channels [1].",
 ],
 tips=[
  "Protections here are local. Outside the city limits the picture can change, so check before you travel to other Louisiana towns.",
  "Atlantic hurricane season runs June 1 to November 30 [8]. Summers are hot and humid.",
  "Southern Decadence draws large crowds. Book lodging far in advance and stay with friends after dark.",
 ],
 trans="The Movement Advancement Project lists a Louisiana law that partly restricts transgender people's use of publicly owned restrooms and facilities consistent with their gender identity [1]. Trans and nonbinary travelers should check the current rules before they go.",
 best_time="Spring and fall are the most comfortable. Southern Decadence is on Labor Day weekend in early September [4][5], which is also hot and falls in hurricane season [8].",
 hoods=[
  ("French Quarter","The center of the LGBTQ scene and of Southern Decadence activity [4]."),
 ],
 transport=dict(
  flights=("best","Louis Armstrong New Orleans International (MSY) is the main airport."),
  bus=("works","Several intercity bus companies serve New Orleans. Check pick-up locations, since some stops are not in the center."),
  train=("works","Amtrak's City of New Orleans runs between Chicago and New Orleans [6]. Amtrak's Crescent also links the city with the Northeast [9]."),
  cruise=("best","New Orleans is a cruise home port, and the Port of New Orleans lists Caribbean itineraries from the city [7]. A cruise is a vacation, not a quick way to travel."),
 ),
 slots=dict(stays=["booking","expedia"], flights=["flights"], ground=["busbud","amtrak"], extra=["cruise","viator"]),
 sources=[
  S_MAP("la","Louisiana"), S_SCOTUS,
  ("New Orleans Code of Ordinances, Chapter 86, Article VI: Discrimination in public accommodations (Municode)","https://library.municode.com/LA/New_Orleans/codes/code_of_ordinances/242810?nodeId=PTIICO_CH86HURE_ARTVIDIPUAC_S86-34CLMELI"),
  ("NewOrleans.com: Southern Decadence guide","https://www.neworleans.com/things-to-do/festivals/lgbt/ultimate-decadence-guide/"),
  ("FOX 8: Southern Decadence takes over New Orleans for 54th annual LGBTQ celebration (Sept. 3, 2026)","https://www.fox8live.com/2026/09/04/southern-decadence-takes-over-new-orleans-54th-annual-lgbtq-celebration/"),
  ("Wikipedia: City of New Orleans (train)","https://en.wikipedia.org/wiki/City_of_New_Orleans_(train)"),
  ("Port of New Orleans: Cruise lines and itineraries","https://portnola.com/cruise/cruise-lines-itineraries"),
  ("National Hurricane Center","https://www.nhc.noaa.gov/"),
  ("Wikipedia: Crescent (train)","https://en.wikipedia.org/wiki/Crescent_(train)"),
 ],
))

GUIDES.append(dict(
 slug="austin", name="Austin", place="Texas", region="US", g1="#e58a1f", g2="#b83a63",
 q="Austin, Texas", iata="AUS",
 tagline="A live-music capital with a tight downtown queer scene, inside a restrictive state.",
 blurb="West 4th Street nightlife, a big August Pride, and city rules that go further than the state.",
 ratings=dict(overall=3.5, legal=3, community=4, practical=4),
 why_rating="Austin's city code protects LGBTQ people in public accommodations and the downtown scene is easy to find, but Texas has no statewide LGBTQ nondiscrimination law and has several state laws that restrict transgender people.",
 why=[
  "Austin's best-known queer nightlife is concentrated downtown along West 4th Street in the Warehouse District, which makes it easy to walk between venues [4].",
  "Austin Pride is in August, not June. The 2026 festival and parade were on Saturday, August 22 [5][6].",
 ],
 legal=[
  "Same-sex marriage is legal in every state, and in November 2025 the Supreme Court declined to take up a petition asking it to revisit the landmark marriage ruling [2].",
  "Texas has no statewide law protecting people from sexual orientation or gender identity discrimination in housing or public accommodations, according to the Movement Advancement Project, and its employment protections are partial and come from local ordinances [1].",
  "Austin's city code on discrimination in public accommodations lists sexual orientation and gender identity among the protected categories [3].",
  "Since a June 2020 Supreme Court ruling, people in every state can seek recourse for employment discrimination based on sexual orientation or gender identity through federal channels [1].",
 ],
 tips=[
  "City protections stop at the city limits. If you road-trip around Texas, check local rules and plan stops.",
  "August Pride is hot. In 2026 local news reported extreme heat and a safety focus at the event [6]. Carry water and plan shade.",
  "Rideshare is easy downtown. Plan your ride back before a late night.",
 ],
 trans="The Movement Advancement Project lists Texas laws that bar transgender people from using publicly owned restrooms and facilities that match their gender identity, and that define sex in state law [1]. Trans and nonbinary travelers should check current rules before they go.",
 best_time="Spring and fall are the most comfortable. August Pride is hot [5][6].",
 hoods=[
  ("West 4th Street (Warehouse District)","The tight downtown cluster of LGBTQ bars, around Lavaca and Colorado streets [4]."),
 ],
 transport=dict(
  flights=("best","Austin-Bergstrom International (AUS) is the main airport."),
  bus=("works","Greyhound, FlixBus, and other coach lines serve Austin, but pick-up locations vary, so check each ticket for the exact stop [7]."),
  train=("works","Amtrak's Texas Eagle serves Austin on its route between Chicago and San Antonio [8]. Service is limited, so check the schedule."),
  cruise=("no","Not realistic. Austin is inland, and the nearest big cruise ports are on the Gulf Coast, a long drive away."),
 ),
 slots=dict(stays=["booking","expedia"], flights=["flights"], ground=["busbud","amtrak"], extra=["viator"]),
 sources=[
  S_MAP("tx","Texas"), S_SCOTUS,
  ("City of Austin Human Rights Commission: Discrimination in public accommodations, City Code Chapter 5-2 (2019)","https://www.austintexas.gov/edims/document.cfm?id=330267"),
  ("Queer Austin: Austin gay bars, clubs and nightlife","https://www.queeraustin.com/guide-gay-bars-austin-texas/"),
  ("Queer Austin: Austin Pride dates and route","https://www.queeraustin.com/austin-pride/"),
  ("KXAN: Extreme heat brings safety focus to Austin Pride 2026 (Aug. 23, 2026)","https://www.kxan.com/news/local/austin/extreme-heat-brings-safety-focus-to-austin-pride-2026/"),
  ("FlixBus: Austin Eastside Bus Plaza stop","https://www.flixbus.com/bus/austin-tx/austin-eastside-bus-plaza"),
  ("Amtrak: Texas Eagle","https://www.amtrak.com/texas-eagle-train"),
 ],
))
