/*
 * RAINBOW ROUTE - AFFILIATE CONFIG (the only file you need to edit)
 * ---------------------------------------------------------------
 * Every affiliate link on the site is a normal public search link by default.
 * When you join a program, paste your IDs below and (if the network gives you a
 * deep-link format) a "template" for each provider. Nothing else needs to change.
 *
 * STATUS AT LAUNCH: no affiliate program joined yet. All IDs below are placeholders,
 * so every link goes to the provider's public site and earns nothing.
 *
 * How a template works:
 *   - Write the tracking link your network's dashboard gives you for a deep link.
 *   - Put {url} where the destination URL goes (it will be URL-encoded for you),
 *     or {url_raw} if the network wants it un-encoded.
 *   - Put {id:some_id_name} where one of your IDs from "ids" below goes.
 *   - Leave template as "" to keep the plain public link.
 *   Example shape only (get the real format from your dashboard, do not guess):
 *     template: "https://YOUR-NETWORK-DOMAIN/click?pid={id:cj_publisher_id}&url={url}"
 */
window.RR_AFFILIATES = {
  ids: {
    travelpayouts_marker: "822681",
    cj_publisher_id:      "YOUR_CJ_PUBLISHER_ID",
    expedia_affiliate_id: "YOUR_EXPEDIA_AFFILIATE_ID",
    awin_publisher_id:    "YOUR_AWIN_PUBLISHER_ID",
    impact_partner_id:    "YOUR_IMPACT_PARTNER_ID",
    viator_partner_id:    "YOUR_VIATOR_PARTNER_ID"
  },
  providers: {
    flights: { label: "Flight search",            program: "Travelpayouts (flight brands) - or Expedia Group / Skyscanner later", template: "" },
    booking: { label: "Booking.com",              program: "Booking.com via CJ",                                                template: "" },
    expedia: { label: "Expedia",                  program: "Expedia Group Affiliate Program",                                    template: "" },
    busbud:  { label: "Busbud (bus + train)",     program: "Busbud via CJ (or Travelpayouts)",                                   template: "" },
    omio:    { label: "Omio (train + bus + flight)", program: "Omio affiliate programme",                                       template: "" },
    amtrak:  { label: "Amtrak",                   program: "None verified - plain link, no commission",                         template: "" },
    cruise:  { label: "Cruise search",            program: "UNVERIFIED - pick a cruise program after joining a network",        template: "" },
    viator:  { label: "Viator tours",             program: "Viator partner program (via CJ or direct)",                          template: "" },
    klook:   { label: "Klook tours + activities", program: "Klook via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=137&marker={id:travelpayouts_marker}&p=4110&trs=617651&u={url}" },
    yesim:   { label: "Yesim travel eSIM",        program: "Yesim via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=224&marker={id:travelpayouts_marker}&p=5998&trs=617651&u={url}" },
    kiwitaxi:{ label: "Kiwitaxi airport transfers", program: "Kiwitaxi via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=1&marker={id:travelpayouts_marker}&p=647&trs=617651&u={url}" },
    localrent:{ label: "Localrent car rental", program: "Localrent via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=87&marker={id:travelpayouts_marker}&p=2043&trs=617651&u={url}" },
    welcomepickups:{ label: "Welcome Pickups", program: "Welcome Pickups via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=627&marker={id:travelpayouts_marker}&p=8919&trs=617651&u={url}" },
    tiqets:  { label: "Tiqets attraction tickets", program: "Tiqets via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=89&marker={id:travelpayouts_marker}&p=2074&trs=617651&u={url}" },
    airalo:  { label: "Airalo travel eSIM", program: "Airalo via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=541&marker={id:travelpayouts_marker}&p=8310&trs=617651&u={url}" },
    gettransfer:{ label: "GetTransfer", program: "GetTransfer via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=147&marker={id:travelpayouts_marker}&p=4439&trs=617651&u={url}" },
    drimsim: { label: "Drimsim travel SIM", program: "Drimsim via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=102&marker={id:travelpayouts_marker}&p=2762&trs=617651&u={url}" },
    getrentacar:{ label: "GetRentacar", program: "GetRentacar via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=222&marker={id:travelpayouts_marker}&p=5996&trs=617651&u={url}" },
    gocity:  { label: "Go City passes", program: "Go City via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=62&marker={id:travelpayouts_marker}&p=1942&trs=617651&u={url}" },
    economybookings:{ label: "EconomyBookings", program: "EconomyBookings via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=10&marker={id:travelpayouts_marker}&p=2018&trs=617651&u={url}" },
    bikesbooking:{ label: "BikesBooking", program: "BikesBooking via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=57&marker={id:travelpayouts_marker}&p=1767&trs=617651&u={url}" },
    qeeq: { label: "QEEQ", program: "QEEQ via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=172&marker={id:travelpayouts_marker}&p=4845&trs=617651&u={url}" },
    wegotrip: { label: "WeGoTrip", program: "WeGoTrip via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=150&marker={id:travelpayouts_marker}&p=4487&trs=617651&u={url}" },
    autoeurope: { label: "Auto Europe", program: "Auto Europe via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=143&marker={id:travelpayouts_marker}&p=4354&trs=617651&u={url}" },
    aviasales: { label: "Aviasales", program: "Aviasales via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=100&marker={id:travelpayouts_marker}&p=4114&trs=617651&u={url}" },
    intui: { label: "Intui.travel", program: "Intui.travel via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=22&marker={id:travelpayouts_marker}&p=657&trs=617651&u={url}" },
    compensair: { label: "Compensair", program: "Compensair via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=86&marker={id:travelpayouts_marker}&p=4129&trs=617651&u={url}" },
    saily: { label: "Saily", program: "Saily via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=629&marker={id:travelpayouts_marker}&p=8979&trs=617651&u={url}" },
    kkday: { label: "KKday", program: "KKday via Travelpayouts (joined Dec 14, 2026)", template: "https://tp.media/r?campaign_id=633&marker={id:travelpayouts_marker}&p=9074&trs=617651&u={url}" },
    gigsky: { label: "GigSky travel eSIM", program: "GigSky via Travelpayouts short link (joined Dec 14, 2026), campaign 636", template: "https://gigsky.tp.st/6n6L2sRR" },
    airhelp: { label: "AirHelp flight compensation", program: "AirHelp via Travelpayouts short link (joined Dec 14, 2026), campaign 120", template: "https://airhelp.tp.st/aCyuQYBt" },
    ferry:   { label: "Ferry operator",           program: "None - direct link to the operator",                                 template: "" }
  }
};
