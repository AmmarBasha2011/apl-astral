"""مولّد تلقائياً — مكتبة astral لـ APL.

مكتبة astral للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية astral، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASTRAL_FUNCS = {
    "استرال_استرال_بودي_بوسيتيون": "astral.AstralBodyPosition",
    "استرال_تابل_4_تابل_4_رو": "astral.table4.Table4Row",
    "استرال_تودي": "astral.today",
    "استرال_جوليان_جولياندي": "astral.julian.julianday",
    "استرال_جوليان_جولياندي_2000": "astral.julian.julianday_2000",
    "استرال_جوليان_جولياندي_إلى_تاريخ_ووقت": "astral.julian.julianday_to_datetime",
    "استرال_جوليان_جولياندي_إلى_جوليانسينتوري": "astral.julian.julianday_to_juliancentury",
    "استرال_جوليان_جولياندي_موديفيد": "astral.julian.julianday_modified",
    "استرال_جوليان_جوليانسينتوري_إلى_جولياندي": "astral.julian.juliancentury_to_julianday",
    "استرال_جوليان_كاليندار": "astral.julian.Calendar",
    "استرال_جوليان_يوم_فراكتيون_إلى_وقت": "astral.julian.day_fraction_to_time",
    "استرال_جيوكودير_أضف_لوكاتيونس": "astral.geocoder.add_locations",
    "استرال_جيوكودير_جمّع": "astral.geocoder.group",
    "استرال_جيوكودير_داتاباس": "astral.geocoder.database",
    "استرال_جيوكودير_كل_لوكاتيونس": "astral.geocoder.all_locations",
    "استرال_جيوكودير_لوكوب": "astral.geocoder.lookup",
    "استرال_جيوكودير_لوكوب_ين_جمّع": "astral.geocoder.lookup_in_group",
    "استرال_دمس_إلى_عشري": "astral.dms_to_float",
    "استرال_ديبريسيون": "astral.Depression",
    "استرال_ريفراكتيون_عند_زينيث": "astral.refraction_at_zenith",
    "استرال_ساعات_إلى_وقت": "astral.hours_to_time",
    "استرال_سون_ادجوست_إلى_هوريزون": "astral.sun.adjust_to_horizon",
    "استرال_سون_ادجوست_إلى_وبسكورينج_فيتور": "astral.sun.adjust_to_obscuring_feature",
    "استرال_سون_ازيموث": "astral.sun.azimuth",
    "استرال_سون_بلوي_ساعة": "astral.sun.blue_hour",
    "استرال_سون_تويليغت": "astral.sun.twilight",
    "استرال_سون_جولدين_ساعة": "astral.sun.golden_hour",
    "استرال_سون_جيوم_متوسط_انومالي_سون": "astral.sun.geom_mean_anomaly_sun",
    "استرال_سون_جيوم_متوسط_لونج_سون": "astral.sun.geom_mean_long_sun",
    "استرال_سون_داون": "astral.sun.dawn",
    "استرال_سون_دقائق_إلى_فرق_زمني": "astral.sun.minutes_to_timedelta",
    "استرال_سون_دوسك": "astral.sun.dusk",
    "استرال_سون_ديريكتيون": "astral.SunDirection",
    "استرال_سون_ديليغت": "astral.sun.daylight",
    "استرال_سون_راهوكالام": "astral.sun.rahukaalam",
    "استرال_سون_زينيث": "astral.sun.zenith",
    "استرال_سون_زينيث_اند_ازيموث": "astral.sun.zenith_and_azimuth",
    "استرال_سون_ساعة_انجل": "astral.sun.hour_angle",
    "استرال_سون_سون": "astral.sun.sun",
    "استرال_سون_سون_ابارينت_لونج": "astral.sun.sun_apparent_long",
    "استرال_سون_سون_ديكليناتيون": "astral.sun.sun_declination",
    "استرال_سون_سون_راد_فيكتور": "astral.sun.sun_rad_vector",
    "استرال_سون_سون_رت_اسينسيون": "astral.sun.sun_rt_ascension",
    "استرال_سون_سون_صحيح_انومولي": "astral.sun.sun_true_anomoly",
    "استرال_سون_سون_صحيح_لونج": "astral.sun.sun_true_long",
    "استرال_سون_سون_يق_من_سينتير": "astral.sun.sun_eq_of_center",
    "استرال_سون_سونريس": "astral.sun.sunrise",
    "استرال_سون_سونسيت": "astral.sun.sunset",
    "استرال_سون_فار_ي": "astral.sun.var_y",
    "استرال_سون_متوسط_وبليكويتي_من_يكليبتيك": "astral.sun.mean_obliquity_of_ecliptic",
    "استرال_سون_ميدنيغت": "astral.sun.midnight",
    "استرال_سون_نون": "astral.sun.noon",
    "استرال_سون_نيغت": "astral.sun.night",
    "استرال_سون_وبليكويتي_كوريكتيون": "astral.sun.obliquity_correction",
    "استرال_سون_وقت_عند_يليفاتيون": "astral.sun.time_at_elevation",
    "استرال_سون_وقت_من_ترانسيت": "astral.sun.time_of_transit",
    "استرال_سون_يق_من_وقت": "astral.sun.eq_of_time",
    "استرال_سون_يكسينتريك_لوكاتيون_يرث_وربيت": "astral.sun.eccentric_location_earth_orbit",
    "استرال_سون_يليفاتيون": "astral.sun.elevation",
    "استرال_سيديريل_جمست": "astral.sidereal.gmst",
    "استرال_سيديريل_لمست": "astral.sidereal.lmst",
    "استرال_لوكاتيون_لوكاتيون": "astral.location.Location",
    "استرال_لوكاتيون_لوكاتيون_بلوي_ساعة": "astral.location.Location.blue_hour",
    "استرال_لوكاتيون_لوكاتيون_تودي": "astral.location.Location.today",
    "استرال_لوكاتيون_لوكاتيون_تويليغت": "astral.location.Location.twilight",
    "استرال_لوكاتيون_لوكاتيون_جولدين_ساعة": "astral.location.Location.golden_hour",
    "استرال_لوكاتيون_لوكاتيون_داون": "astral.location.Location.dawn",
    "استرال_لوكاتيون_لوكاتيون_دوسك": "astral.location.Location.dusk",
    "استرال_لوكاتيون_لوكاتيون_ديليغت": "astral.location.Location.daylight",
    "استرال_لوكاتيون_لوكاتيون_راهوكالام": "astral.location.Location.rahukaalam",
    "استرال_لوكاتيون_لوكاتيون_سولار_ازيموث": "astral.location.Location.solar_azimuth",
    "استرال_لوكاتيون_لوكاتيون_سولار_زينيث": "astral.location.Location.solar_zenith",
    "استرال_لوكاتيون_لوكاتيون_سولار_يليفاتيون": "astral.location.Location.solar_elevation",
    "استرال_لوكاتيون_لوكاتيون_سون": "astral.location.Location.sun",
    "استرال_لوكاتيون_لوكاتيون_سونريس": "astral.location.Location.sunrise",
    "استرال_لوكاتيون_لوكاتيون_سونسيت": "astral.location.Location.sunset",
    "استرال_لوكاتيون_لوكاتيون_مون_فاس": "astral.location.Location.moon_phase",
    "استرال_لوكاتيون_لوكاتيون_مونريس": "astral.location.Location.moonrise",
    "استرال_لوكاتيون_لوكاتيون_مونسيت": "astral.location.Location.moonset",
    "استرال_لوكاتيون_لوكاتيون_ميدنيغت": "astral.location.Location.midnight",
    "استرال_لوكاتيون_لوكاتيون_نون": "astral.location.Location.noon",
    "استرال_لوكاتيون_لوكاتيون_نيغت": "astral.location.Location.night",
    "استرال_لوكاتيون_لوكاتيون_وقت_عند_يليفاتيون": "astral.location.Location.time_at_elevation",
    "استرال_لوكاتيون_معلومات": "astral.LocationInfo",
    "استرال_مون_ازيموث": "astral.moon.azimuth",
    "استرال_مون_ترانسيت_يفينت": "astral.moon.TransitEvent",
    "استرال_مون_ريسيسيت": "astral.moon.riseset",
    "استرال_مون_زينيث": "astral.moon.zenith",
    "استرال_مون_سجن": "astral.moon.sgn",
    "استرال_مون_سون_متوسط_انومولي": "astral.moon.sun_mean_anomoly",
    "استرال_مون_سون_متوسط_لونجيتود": "astral.moon.sun_mean_longitude",
    "استرال_مون_فاس": "astral.moon.phase",
    "استرال_مون_فينوس_متوسط_لونجيتود": "astral.moon.venus_mean_longitude",
    "استرال_مون_لونجيتود_لونار_اسيندينج_نود": "astral.moon.longitude_lunar_ascending_node",
    "استرال_مون_مون_ارجومينت_من_لاتيتود": "astral.moon.moon_argument_of_latitude",
    "استرال_مون_مون_بوسيتيون": "astral.moon.moon_position",
    "استرال_مون_مون_ترانسيت_يفينت": "astral.moon.moon_transit_event",
    "استرال_مون_مون_متوسط_انومولي": "astral.moon.moon_mean_anomoly",
    "استرال_مون_مون_متوسط_لونجيتود": "astral.moon.moon_mean_longitude",
    "استرال_مون_مون_متوسط_يلونجاتيون_فروم_سون": "astral.moon.moon_mean_elongation_from_sun",
    "استرال_مون_مونريس": "astral.moon.moonrise",
    "استرال_مون_مونسيت": "astral.moon.moonset",
    "استرال_مون_نو_ترانسيت": "astral.moon.NoTransit",
    "استرال_مون_يليفاتيون": "astral.moon.elevation",
    "استرال_مون_ينتيربولات": "astral.moon.interpolate",
    "استرال_نو": "astral.now",
    "استرال_وبسيرفير": "astral.Observer",
    "استرال_وقت_إلى_ثوانٍ": "astral.time_to_seconds",
    "استرال_وقت_إلى_ساعات": "astral.time_to_hours",
}

ASTRAL_CONSTS = {
    "استرال_تابل_4_D": "astral.table4.D",
    "استرال_تابل_4_L2": "astral.table4.L2",
    "استرال_سون_SUN_ابارينت_راديوس": "astral.sun.SUN_APPARENT_RADIUS",
    "استرال_مون_MOON_ابارينت_راديوس": "astral.moon.MOON_APPARENT_RADIUS",
}

IMPORT_MODULES = ['astral', 'astral.geocoder', 'astral.julian', 'astral.location', 'astral.moon', 'astral.sidereal', 'astral.sun', 'astral.table4']
IMPORT_CHECK = r"(?<![\w.])(?:astral)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASTRAL_HELP = [
    "# astral - مكتبة astral للغة APL",
]

_ASTRAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _astral_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASTRAL_CONSTS:
        return ASTRAL_CONSTS[word]
    if word in ASTRAL_FUNCS:
        return ASTRAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASTRAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASTRAL_TOKEN.sub(_astral_replace, text)
