# -*- coding: utf-8 -*-
from data_us import S_SCOTUS  # noqa  (not used for intl, kept for symmetry)
GUIDES_INTL = []

S_MX_ADV = ("U.S. Department of State: Mexico travel advisory (check the current version)","https://travel.state.gov/content/travel/en/traveladvisories/traveladvisories/mexico-travel-advisory.html")
S_MX_MARR = ("Al Jazeera: Same-sex marriage becomes legal nationwide in Mexico (Oct. 27, 2022)","https://www.aljazeera.com/news/2022/10/27/same-sex-marriage-is-now-legal-nationwide-in-mexico")
S_MX_CONST = ("Constitution of Mexico (Cámara de Diputados), Article 1 prohibits discrimination including on grounds of sexual preferences","https://www.diputados.gob.mx/LeyesBiblio/pdf/CPEUM.pdf")

GUIDES_INTL.append(dict(
 slug="puerto-vallarta", name="Puerto Vallarta", place="Mexico", region="International", g1="#e0662c", g2="#1b8aa8",
 q="Puerto Vallarta, Mexico", iata="PVR",
 tagline="A Pacific beach town with a famous gay beach and a walkable Zona Romántica.",
 blurb="Sun, sea, and a long-running LGBTQ scene, with a State Department advisory to read first.",
 ratings=dict(overall=4.0, legal=4, community=5, practical=3),
 why_rating="Same-sex marriage is legal nationwide in Mexico and the community here is highly visible. We score practical context lower because Puerto Vallarta is in Jalisco, which the State Department lists at a higher advisory level than Mexico overall.",
 why=[
  "Puerto Vallarta is one of the best-known LGBTQ beach destinations in the Americas. The Zona Romántica (Old Town) is the center of the scene [3], and Playa de los Muertos is a famous gay beach [4].",
  "Vallarta Pride's official 2026 calendar opened with a civic flag-raising ceremony on May 17 [5].",
 ],
 legal=[
  "Same-sex marriage is legal in every Mexican state, after Tamaulipas approved it in October 2022 [1].",
  "Mexico's constitution prohibits discrimination on several grounds, including sexual preferences [6].",
  "The U.S. State Department rates Mexico overall at Level 2, exercise increased caution, and assigns a separate level to each state. Puerto Vallarta is in Jalisco, which the advisory lists at Level 3, reconsider travel. Read the Jalisco section of the current advisory, including which areas it names, before you book [2].",
 ],
 tips=[
  "Read the current State Department advisory and sign up for its traveler alerts before you go [2].",
  "Public displays of affection are common in the Zona Romántica, but use the same judgment you would use at home when you are away from the tourist core.",
  "Use licensed taxis or rideshare at night, and keep a copy of your passport and itinerary with someone at home.",
 ],
 trans="We did not find a specific, current source on trans-related legal recognition and local resources for travelers, so we do not rate that here. Contact LGBTQ organizations in the city before you go.",
 best_time="November to May has the best weather. The rainy season runs June to October, with lower prices and fewer visitors [7].",
 hoods=[
  ("Zona Romántica (Old Town)","The center of the LGBTQ scene, with bars, restaurants, and Pride events [3]."),
  ("Playa de los Muertos","A beach at the edge of the Zona Romántica that is a well-known gay beach [4]."),
 ],
 transport=dict(
  flights=("best","The usual way in. Nonstop flights link Los Angeles and Puerto Vallarta on several US airlines [8]. Connections are available from many other cities."),
  bus=("no","Not realistic from the US. It would mean crossing the border and a very long bus ride through Mexico."),
  train=("no","Not an option. No passenger train serves Puerto Vallarta."),
  cruise=("works","Puerto Vallarta is a stop on many Mexican Riviera cruises that leave from California ports [9]. A cruise gives you a day or less in port, so it works better as a sampler than as a full trip."),
 ),
 slots=dict(stays=["booking","expedia"], flights=["flights"], ground=["omio"], extra=["cruise","viator"]),
 sources=[
  S_MX_MARR, S_MX_ADV,
  ("Gayety: Puerto Vallarta gay guide","https://gayety.com/puerto-vallarta-gay"),
  ("Out x Out: LGBTQ guide to Puerto Vallarta","https://outxout.com/blog/lgbtq-guide-puerto-vallarta"),
  ("Vallarta Pride 2026: official calendar","https://vallartapride.org/en/calendario-oficial/"),
  S_MX_CONST,
  ("Mexico Travel and Leisure: Best time to visit Puerto Vallarta","https://www.mexicotravelandleisure.com/blog/best-time-to-visit-puerto-vallarta/"),
  ("2LNR: PVR to LAX flights","https://2lnr.com/routes/pvr-lax"),
  ("California Cruise Guide: Mexican Riviera cruises from California","https://www.californiacruiseguide.com/mexican-riviera.html"),
 ],
))

GUIDES_INTL.append(dict(
 slug="mexico-city", name="Mexico City", place="Mexico", region="International", g1="#b7345a", g2="#2f8f6b",
 q="Mexico City, Mexico", iata="MEX",
 tagline="A huge, vibrant capital where same-sex marriage has been legal since 2010.",
 blurb="Museums, food, a massive Pride march, and a long legal track record.",
 ratings=dict(overall=4.0, legal=4, community=5, practical=3.5),
 why_rating="Mexico City legalized same-sex marriage first in the country and its Pride march is enormous. We score practical context at 3.5 because Mexico is at Level 2 overall on the State Department's scale and big-city safety habits matter.",
 why=[
  "Mexico City was the first place in Mexico to open marriage to same-sex couples, and the Mexican Supreme Court upheld that law in 2010 [2].",
  "The city's Pride march is huge. City officials reported about 800,000 attendees in 2025 [5], and the 2026 march was the 48th edition, held on Saturday, June 27 [6]. Zona Rosa is a well-known LGBTQ nightlife neighborhood [7].",
 ],
 legal=[
  "Same-sex marriage is legal in every Mexican state, after Tamaulipas approved it in October 2022 [1]. Mexico City's own law came first, and the Supreme Court upheld it in 2010 [2].",
  "Mexico's constitution prohibits discrimination on several grounds, including sexual preferences [3].",
  "The U.S. State Department rates Mexico overall at Level 2, exercise increased caution, with a separate level for each state. Check the current Mexico City entry before you travel [4].",
 ],
 tips=[
  "Read the current State Department advisory and enroll in its traveler alerts before you go [4].",
  "Mexico City sits at about 7,300 feet above sea level. Drink water, go easy on alcohol the first day, and pace yourself.",
  "Use rideshare or licensed taxis at night, and keep your phone and wallet out of sight on crowded streets.",
 ],
 trans="We did not find a specific, current source on trans-related legal recognition and local resources for travelers, so we do not rate that here. Contact local LGBTQ organizations before you go.",
 best_time="The Pride march is on the last weekend in June. The 2026 march was held in rain, so pack for showers [6]. We did not source other seasonal advice for this guide, so check a current weather source before you book.",
 hoods=[
  ("Zona Rosa","A central neighborhood known for LGBTQ bars and nightlife [7]."),
 ],
 transport=dict(
  flights=("best","The only practical option from the US. Mexico City International (MEX) has many nonstop flights from US cities."),
  bus=("no","Not realistic. The border is far away, and the trip would be a multi-day bus ride."),
  train=("no","Not an option. No passenger train links the US and Mexico City."),
  cruise=("no","Not applicable. Mexico City is far inland."),
 ),
 slots=dict(stays=["booking","expedia"], flights=["flights"], ground=["omio"], extra=["viator"]),
 sources=[
  S_MX_MARR,
  ("ICJ: Acción de Inconstitucionalidad 2/2010, Mexican Supreme Court (Aug. 10, 2010)","https://www.icj.org/sogicasebook/accion-de-inconstitucionalidad-22010-mexican-supreme-court-of-justice-10-august-2010/"),
  S_MX_CONST, S_MX_ADV,
  ("La Razón: Asisten 800 mil personas a la Marcha del Orgullo LGBT+ en CDMX (June 29, 2025)","https://www.razon.com.mx/ciudad/2025/06/29/asisten-800-mil-personas-a-la-marcha-del-orgullo-lgbt-en-cdmx-reportan-saldo-blanco/"),
  ("La Razón: Marcha del Orgullo LGBT+ 2026, edición 48 en CDMX (June 27, 2026)","https://www.razon.com.mx/ciudad/2026/06/27/marcha-del-orgullo-lgbt-2026-en-cdmx-sigue-lo-mas-relevante-al-momento/"),
  ("Wikipedia: Zona Rosa, Mexico City","https://en.wikipedia.org/wiki/Zona_Rosa,_Mexico_City"),
 ],
))

GUIDES_INTL.append(dict(
 slug="montreal", name="Montreal", place="Quebec, Canada", region="International", g1="#2a5db0", g2="#b13a6b",
 q="Montreal, Quebec", iata="YUL",
 tagline="A bilingual city with one of North America's largest LGBTQ villages.",
 blurb="The Village, a huge August Pride, and a train that runs from New York.",
 ratings=dict(overall=4.5, legal=5, community=5, practical=4),
 why_rating="Same-sex marriage has been legal across Canada since 2005, and Quebec's charter explicitly protects sexual orientation and gender identity or expression. We hold back half a point because we only checked those two laws directly.",
 why=[
  "Tourisme Montréal describes the city as home to one of the largest LGBTQ+ villages in North America, with a roughly kilometre-long pedestrian mall on Sainte-Catherine Street East that hosts free outdoor events all summer [3].",
  "The 20th Fierté Montréal festival ran from July 31 to August 9, 2026, and organizers reported more than one million participants [4][5].",
 ],
 legal=[
  "Same-sex marriage has been legal across Canada since the Civil Marriage Act of 2005 [2].",
  "Quebec's Charter of Human Rights and Freedoms guarantees equal recognition and exercise of rights without distinction based on, among other grounds, gender identity or expression and sexual orientation [1].",
  "US citizens need a passport to fly to Canada. Check the current entry rules before you book.",
 ],
 tips=[
  "The city is bilingual, and many people in the Village and downtown speak English, but a little French is appreciated.",
  "Winters are very cold. If you go in summer, expect the Village to be at its liveliest and book Pride-week lodging early [3][4].",
 ],
 trans="Quebec's charter lists gender identity or expression as a protected ground [1]. We did not source other trans-specific rules, so we do not rate them here.",
 best_time="Summer, when the Village's pedestrian street hosts events and Pride runs from late July into August [3][4].",
 hoods=[
  ("The Village (Le Village)","The LGBTQ district on Sainte-Catherine Street East, with a pedestrian mall in summer [3]. Metro stops include Berri-UQAM, Beaudry, and Papineau."),
 ],
 transport=dict(
  flights=("best","Montréal-Trudeau (YUL) has regular service from many US cities."),
  bus=("works","Intercity buses connect Montreal with northeastern US cities. They are usually cheaper than other options and take longer. Compare operators and border-crossing times."),
  train=("works","Amtrak's Adirondack runs daily between New York and Montreal, about 12 hours [6]. Plan for a customs and immigration check on the way."),
  cruise=("limited","Limited and seasonal. Some river and coastal cruise itineraries call at Montreal, but this is not a practical way to get there for most trips. Check cruise-line schedules."),
 ),
 slots=dict(stays=["booking","expedia"], flights=["flights"], ground=["busbud","amtrak","omio"], extra=["viator"]),
 sources=[
  ("Légis Québec: Charter of human rights and freedoms, section 10","https://www.legisquebec.gouv.qc.ca/en/version/cs/c-12?code=se:10&history=20251020"),
  ("Justice Laws Website: Civil Marriage Act (S.C. 2005, c. 33)","https://laws-lois.justice.gc.ca/eng/acts/c-31.5/"),
  ("Tourisme Montréal: Summer in the LGBTQ+ Village","https://www.mtl.org/en/experience/summer-village"),
  ("Tourisme Montréal: Montréal Pride shows its colours","https://www.mtl.org/en/experience/montreal-pride-returns"),
  ("Fierté Montréal: 2026 festival wrap-up press release (in French)","https://fiertemontreal.com/fr/festival-2026/recapitulatif-festival-2026-communique-de-presse"),
  ("Amtrak: Adirondack timetable (PDF)","https://content.amtrak.com/content/timetable/Adirondack.pdf"),
 ],
))

GUIDES_INTL.append(dict(
 slug="lisbon", name="Lisbon", place="Portugal", region="International", g1="#e0a02b", g2="#2d6fa8",
 q="Lisbon, Portugal", iata="LIS",
 tagline="A sunny, hilly capital that is easy to reach from the East Coast.",
 blurb="Príncipe Real, Pride in June, and nonstop flights from New York.",
 ratings=dict(overall=4.5, legal=4.5, community=4, practical=5),
 why_rating="Portugal has had same-sex marriage since 2010 and ranks 12th of 49 European countries on ILGA-Europe's 2026 Rainbow Map. The scene is relaxed rather than huge, and we only checked the marriage and Rainbow Map facts directly.",
 why=[
  "Lisbon is a very accessible European trip for Americans, with nonstop flights from New York [6]. The Príncipe Real and Bairro Alto neighborhoods are the usual starting points for LGBTQ travelers [4].",
  "Arraial Lisboa Pride is a free celebration held in the downtown Praça do Comércio, typically on a Saturday in late June [5].",
 ],
 legal=[
  "Same-sex marriage has been legal in Portugal since 2010 [3].",
  "ILGA-Europe's 2026 Rainbow Map, which scores 49 European countries on LGBTI human rights laws and policies, places Portugal 12th at 67 percent. For comparison, Spain is first at 89 percent [1][2].",
  "The Rainbow Map is a legal and policy ranking. It is not a measure of day-to-day safety, which varies by neighborhood and situation.",
 ],
 tips=[
  "Lisbon is hilly and its sidewalks are often cobbled. Wear comfortable shoes.",
  "Standard big-city precautions apply: watch for pickpockets on crowded trams and in tourist areas.",
 ],
 trans="We did not source specific trans-related legal recognition rules for Portugal, so we do not rate that here. The Rainbow Map country page breaks down legal gender recognition and other categories [1].",
 best_time="April to June and September to October are a good balance of weather and crowds [4]. Pride is in late June [5].",
 hoods=[
  ("Príncipe Real","A relaxed, queer-leaning neighborhood with cafes and boutiques [4]."),
  ("Bairro Alto","A nightlife district with bars and a busy street scene [4]."),
 ],
 transport=dict(
  flights=("best","Nonstop flights link New York (JFK) and Lisbon on Delta and TAP Portugal [6]. Other US cities may have nonstop or one-stop options as well."),
  bus=("no","Not realistic from the US. Once you are in Europe, buses and trains are useful for onward trips within Portugal."),
  train=("no","Not an option from the US. Within Portugal, trains are a good way to reach other cities."),
  cruise=("limited","A transatlantic crossing is possible. Some repositioning and crossing voyages call at or depart from Lisbon [7]. These are long, scheduled seasonally, and are a vacation in themselves, not a shortcut."),
 ),
 slots=dict(stays=["booking","expedia"], flights=["flights"], ground=["omio"], extra=["cruise","viator"]),
 sources=[
  ("ILGA-Europe Rainbow Map: Portugal","https://rainbowmap.ilga-europe.org/countries/portugal/"),
  ("ILGA-Europe: Rainbow Map 2026","https://www.ilga-europe.org/report/rainbow-map-2026/"),
  ("Wikipedia: Same-sex marriage in Portugal","https://en.wikipedia.org/wiki/Same-sex_marriage_in_Portugal"),
  ("Pride Travelers: Gay Lisbon travel guide 2026","https://pridetravelers.com/gay-lisbon-travel-guide-2026/"),
  ("VisitCity: Arraial Lisboa Pride","https://visitcity.travel/en/lisbon/events/arraial-pride"),
  ("Directflights.com: Direct flights from New York to Lisbon (JFK-LIS)","https://www.directflights.com/JFK-LIS"),
  ("Get Cruise Info: Transatlantic cruises from Lisbon","https://getcruiseinfo.com/transatlantic-cruises/transatlantic-cruises-from-lisbon.php"),
 ],
))

GUIDES_INTL.append(dict(
 slug="berlin", name="Berlin", place="Germany", region="International", g1="#4a3a8f", g2="#d6453a",
 q="Berlin, Germany", iata="BER",
 tagline="A city with a century of queer history and a very visible scene.",
 blurb="Schöneberg's rainbow quarter, the Schwules Museum, and a July Pride weekend.",
 ratings=dict(overall=4.5, legal=4.5, community=5, practical=5),
 why_rating="Germany has had marriage equality since 2017 and ranks 7th of 49 European countries on ILGA-Europe's 2026 Rainbow Map. Berlin's queer history is part of the city's identity. We only checked the marriage and Rainbow Map facts directly.",
 why=[
  "The area around Nollendorfplatz in Schöneberg has been a center of Berlin's queer life since the 1920s and flies the rainbow flag today [4]. The Schwules Museum, Berlin's gay museum, is at Lützowstraße 7 [5].",
  "Christopher Street Day, Berlin's Pride, is one of the city's biggest events, and the 2026 parade was on July 25 [6].",
 ],
 legal=[
  "Same-sex marriage has been legal in Germany since October 1, 2017. The Bundestag passed it on June 30, 2017, and the president signed it in July [1][2].",
  "ILGA-Europe's 2026 Rainbow Map, which scores 49 European countries on LGBTI human rights laws and policies, places Germany 7th at 70 percent [3].",
  "The Rainbow Map is a legal and policy ranking. It is not a measure of day-to-day safety, which varies by neighborhood and situation.",
 ],
 tips=[
  "Berlin is large and spread out, with a good public transit system. Plan which neighborhood you want to base yourself in.",
  "Pride weekend books up early. Reserve lodging well in advance if you go in July.",
 ],
 trans="We did not source specific trans-related legal recognition rules for Germany, so we do not rate that here. The Rainbow Map country page breaks down legal gender recognition and other categories [7].",
 best_time="Late July for Christopher Street Day [6]. We did not source seasonal weather advice, so check a current weather source before you book.",
 hoods=[
  ("Schöneberg (Nollendorfplatz)","Berlin's long-established LGBTQ neighborhood, with bars, cafes, and queer history [4]."),
  ("Schwules Museum","A museum dedicated to LGBTQ history and culture, at Lützowstraße 7 [5]."),
 ],
 transport=dict(
  flights=("best","The practical way to reach Berlin from the US. Most itineraries use Berlin Brandenburg (BER), often with a connection at a European or US hub."),
  bus=("no","Not realistic from the US. Within Europe, long-distance buses and trains are common ways to reach Berlin from other cities."),
  train=("limited","Not from the US, but trains are an excellent way to reach Berlin from other European cities once you are on the continent."),
  cruise=("no","A transatlantic crossing ends at a European port, not in Berlin, so you would still need a train or flight afterward."),
 ),
 slots=dict(stays=["booking","expedia"], flights=["flights"], ground=["omio"], extra=["viator"]),
 sources=[
  ("Wikipedia: Same-sex marriage in Germany","https://en.wikipedia.org/wiki/Same-sex_marriage_in_Germany"),
  ("Deutsche Welle: German president signs gay marriage bill into law (July 21, 2017)","https://www.dw.com/en/german-president-signs-gay-marriage-bill-into-law/a-39795137"),
  ("ILGA-Europe: Rainbow Map 2026","https://www.ilga-europe.org/report/rainbow-map-2026/"),
  ("visitBerlin: Nollendorfplatz and Winterfeldtplatz","https://www.visitberlin.de/en/nollendorfplatz-winterfeldtplatz"),
  ("Berlin Authority: Schwules Museum Berlin","https://berlinauthority.com/en/attractions/schwules-museum-berlin"),
  ("BerlinWalk: Berlin Pride Week 2026 timeline","https://www.berlinwalk.com/tools/berlin-pride-week-timeline"),
  ("ILGA-Europe Rainbow Map: Germany country page","https://rainbowmap.ilga-europe.org/countries/germany/"),
 ],
))
