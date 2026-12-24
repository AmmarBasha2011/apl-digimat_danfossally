"""مولّد تلقائياً — مكتبة digimat_danfossally لـ APL.

مكتبة digimat_danfossally للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية digimat.danfossally، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DIGIMAT_DANFOSSALLY_FUNCS = {
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي": "digimat.danfossally.danfoss.DanfossAlly",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_اوث": "digimat.danfossally.danfoss.DanfossAlly.auth",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_تابل": "digimat.danfossally.danfoss.DanfossAlly.table",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_توكين": "digimat.danfossally.danfoss.DanfossAlly.token",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_جلب_ديفيسيس_رادياتور_ثيرموستات": "digimat.danfossally.danfoss.DanfossAlly.getDevicesRadiatorThermostat",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_جلب_ديفيسيس_سينسور": "digimat.danfossally.danfoss.DanfossAlly.getDevicesSensor",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_جلب_ديفيسيس_فروم_نوع": "digimat.danfossally.danfoss.DanfossAlly.getDevicesFromType",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_جلب_ديفيسيس_يكون_2_ثيرموستات": "digimat.danfossally.danfoss.DanfossAlly.getDevicesIcon2Thermostat",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_جلب_فيرسيون": "digimat.danfossally.danfoss.DanfossAlly.getVersion",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_دو_GET": "digimat.danfossally.danfoss.DanfossAlly.doGET",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_دو_POST": "digimat.danfossally.danfoss.DanfossAlly.doPOST",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_دو_ريكويست": "digimat.danfossally.danfoss.DanfossAlly.doRequest",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_ديبوج": "digimat.danfossally.danfoss.DanfossAlly.debug",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_ديفيسيس": "digimat.danfossally.danfoss.DanfossAlly.devices",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_ديفيك": "digimat.danfossally.danfoss.DanfossAlly.device",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_رادياتور": "digimat.danfossally.danfoss.DanfossAlly.radiator",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_ريتريف_ديفيسيس": "digimat.danfossally.danfoss.DanfossAlly.retrieveDevices",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_ريسيت": "digimat.danfossally.danfoss.DanfossAlly.reset",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_ريفريش": "digimat.danfossally.danfoss.DanfossAlly.refresh",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_سينسور": "digimat.danfossally.danfoss.DanfossAlly.sensor",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_عدد": "digimat.danfossally.danfoss.DanfossAlly.count",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_كل": "digimat.danfossally.danfoss.DanfossAlly.all",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_نوديبوج": "digimat.danfossally.danfoss.DanfossAlly.nodebug",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_هل_ديبوج": "digimat.danfossally.danfoss.DanfossAlly.isDebug",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_هيديرس": "digimat.danfossally.danfoss.DanfossAlly.headers",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_ورل": "digimat.danfossally.danfoss.DanfossAlly.url",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_يكون_2": "digimat.danfossally.danfoss.DanfossAlly.icon2",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ثيرموستات": "digimat.danfossally.danfoss.DanfossThermostat",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ثيرموستات_جلب_ريجولاتور_ديماند": "digimat.danfossally.danfoss.DanfossThermostat.getRegulatorDemand",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ثيرموستات_ديكود_ستاتوس": "digimat.danfossally.danfoss.DanfossThermostat.decodeStatus",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ثيرموستات_سترفالوي": "digimat.danfossally.danfoss.DanfossThermostat.strvalue",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ثيرموستات_هل_مانوال": "digimat.danfossally.danfoss.DanfossThermostat.isManual",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ثيرموستات_هل_نمط_اوي": "digimat.danfossally.danfoss.DanfossThermostat.isModeAway",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ثيرموستات_هل_نمط_باوس": "digimat.danfossally.danfoss.DanfossThermostat.isModePause",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ثيرموستات_هل_نمط_كومفورت": "digimat.danfossally.danfoss.DanfossThermostat.isModeComfort",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ثيرموستات_هل_نمط_هوليدي": "digimat.danfossally.danfoss.DanfossThermostat.isModeHoliday",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ثيرموستات_هل_هيتينج": "digimat.danfossally.danfoss.DanfossThermostat.isHeating",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك": "digimat.danfossally.danfoss.DanfossDevice",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك_اج": "digimat.danfossally.danfoss.DanfossDevice.age",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك_تابل": "digimat.danfossally.danfoss.DanfossDevice.table",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك_جلب_ستاتوس": "digimat.danfossally.danfoss.DanfossDevice.getStatus",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك_جلب_ستاتوس_عشري": "digimat.danfossally.danfoss.DanfossDevice.getStatusFloat",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك_ديكود_ستاتوس": "digimat.danfossally.danfoss.DanfossDevice.decodeStatus",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك_ريتريف_ستاتوس": "digimat.danfossally.danfoss.DanfossDevice.retrieveStatus",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك_ريفريش": "digimat.danfossally.danfoss.DanfossDevice.refresh",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك_سترفالوي": "digimat.danfossally.danfoss.DanfossDevice.strvalue",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك_ستور_ستاتوس": "digimat.danfossally.danfoss.DanfossDevice.storeStatus",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك_سيجنال_ريفريش_ريكويست": "digimat.danfossally.danfoss.DanfossDevice.signalRefreshRequest",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك_ضبط_ونلين": "digimat.danfossally.danfoss.DanfossDevice.setOnline",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك_هل_خطأ": "digimat.danfossally.danfoss.DanfossDevice.isError",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك_هل_ماتشينج": "digimat.danfossally.danfoss.DanfossDevice.isMatching",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك_هل_ماتشينج_نوع": "digimat.danfossally.danfoss.DanfossDevice.isMatchingType",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك_هل_ونلين": "digimat.danfossally.danfoss.DanfossDevice.isOnline",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك_ينهيبيت": "digimat.danfossally.danfoss.DanfossDevice.inhibit",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_ديفيك_ينيت_فروم_بيانات": "digimat.danfossally.danfoss.DanfossDevice.initFromData",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_رادياتور_ثيرموستات": "digimat.danfossally.danfoss.DanfossRadiatorThermostat",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_رادياتور_ثيرموستات_ديكود_ستاتوس": "digimat.danfossally.danfoss.DanfossRadiatorThermostat.decodeStatus",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_روم_سينسور": "digimat.danfossally.danfoss.DanfossRoomSensor",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_روم_سينسور_ديكود_ستاتوس": "digimat.danfossally.danfoss.DanfossRoomSensor.decodeStatus",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_روم_سينسور_سترفالوي": "digimat.danfossally.danfoss.DanfossRoomSensor.strvalue",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_لوجير": "digimat.danfossally.danfoss.DanfossLogger",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_لوجير_إنشاء": "digimat.danfossally.danfoss.DanfossLogger.create",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_لوجير_تكب": "digimat.danfossally.danfoss.DanfossLogger.tcp",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_لوجير_نول": "digimat.danfossally.danfoss.DanfossLogger.null",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_يكون_2_ثيرموستات": "digimat.danfossally.danfoss.DanfossIcon2Thermostat",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_يكون_2_ثيرموستات_ديكود_ستاتوس": "digimat.danfossally.danfoss.DanfossIcon2Thermostat.decodeStatus",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_يكون_2_ثيرموستات_هل_هيتينج": "digimat.danfossally.danfoss.DanfossIcon2Thermostat.isHeating",
}

DIGIMAT_DANFOSSALLY_CONSTS = {
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_API_URL": "digimat.danfossally.danfoss.DanfossAlly.API_URL",
    "ديجيمات_دانفوسالي_دانفوسالي_دانفوس_دانفوس_الي_RETRY_DELAY": "digimat.danfossally.danfoss.DanfossAlly.RETRY_DELAY",
}

IMPORT_MODULES = ['digimat.danfossally', 'digimat.danfossally.danfoss']
IMPORT_CHECK = r"(?<![\w.])(?:digimat.danfossally)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DIGIMAT_DANFOSSALLY_HELP = [
    "# digimat_danfossally - مكتبة digimat_danfossally للغة APL",
]

_DIGIMAT_DANFOSSALLY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _digimat_danfossally_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DIGIMAT_DANFOSSALLY_CONSTS:
        return DIGIMAT_DANFOSSALLY_CONSTS[word]
    if word in DIGIMAT_DANFOSSALLY_FUNCS:
        return DIGIMAT_DANFOSSALLY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DIGIMAT_DANFOSSALLY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DIGIMAT_DANFOSSALLY_TOKEN.sub(_digimat_danfossally_replace, text)
