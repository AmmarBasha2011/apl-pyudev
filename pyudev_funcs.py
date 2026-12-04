"""مولّد تلقائياً — مكتبة pyudev لـ APL.

مكتبة pyudev للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyudev، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYUDEV_FUNCS = {
    "بيوديف_ديسكوفير_ديسكوفيري": "pyudev.discover.Discovery",
    "بيوديف_ديسكوفير_ديسكوفيري_جلب_ديفيسيس": "pyudev.discover.Discovery.get_devices",
    "بيوديف_ديسكوفير_ديسكوفيري_سيتوب": "pyudev.discover.Discovery.setup",
    "بيوديف_ديسكوفير_ديفيك_اسم_هيبوثيسيس": "pyudev.discover.DeviceNameHypothesis",
    "بيوديف_ديسكوفير_ديفيك_اسم_هيبوثيسيس_جد_سوبسيستيمس": "pyudev.discover.DeviceNameHypothesis.find_subsystems",
    "بيوديف_ديسكوفير_ديفيك_اسم_هيبوثيسيس_طابق": "pyudev.discover.DeviceNameHypothesis.match",
    "بيوديف_ديسكوفير_ديفيك_اسم_هيبوثيسيس_لوكوب": "pyudev.discover.DeviceNameHypothesis.lookup",
    "بيوديف_ديسكوفير_ديفيك_رقم_هيبوثيسيس": "pyudev.discover.DeviceNumberHypothesis",
    "بيوديف_ديسكوفير_ديفيك_رقم_هيبوثيسيس_جد_سوبسيستيمس": "pyudev.discover.DeviceNumberHypothesis.find_subsystems",
    "بيوديف_ديسكوفير_ديفيك_رقم_هيبوثيسيس_طابق": "pyudev.discover.DeviceNumberHypothesis.match",
    "بيوديف_ديسكوفير_ديفيك_رقم_هيبوثيسيس_لوكوب": "pyudev.discover.DeviceNumberHypothesis.lookup",
    "بيوديف_ديسكوفير_ديفيك_مسار_هيبوثيسيس": "pyudev.discover.DevicePathHypothesis",
    "بيوديف_ديسكوفير_ديفيك_مسار_هيبوثيسيس_طابق": "pyudev.discover.DevicePathHypothesis.match",
    "بيوديف_ديسكوفير_ديفيك_مسار_هيبوثيسيس_لوكوب": "pyudev.discover.DevicePathHypothesis.lookup",
    "بيوديف_ديسكوفير_ديفيك_ملف_هيبوثيسيس": "pyudev.discover.DeviceFileHypothesis",
    "بيوديف_ديسكوفير_ديفيك_ملف_هيبوثيسيس_جلب_لينك_ديرس": "pyudev.discover.DeviceFileHypothesis.get_link_dirs",
    "بيوديف_ديسكوفير_ديفيك_ملف_هيبوثيسيس_سيتوب": "pyudev.discover.DeviceFileHypothesis.setup",
    "بيوديف_ديسكوفير_ديفيك_ملف_هيبوثيسيس_طابق": "pyudev.discover.DeviceFileHypothesis.match",
    "بيوديف_ديسكوفير_ديفيك_ملف_هيبوثيسيس_لوكوب": "pyudev.discover.DeviceFileHypothesis.lookup",
    "بيوديف_ديسكوفير_هيبوثيسيس": "pyudev.discover.Hypothesis",
    "بيوديف_ديسكوفير_هيبوثيسيس_جلب_ديفيسيس": "pyudev.discover.Hypothesis.get_devices",
    "بيوديف_ديسكوفير_هيبوثيسيس_سيتوب": "pyudev.discover.Hypothesis.setup",
    "بيوديف_ديسكوفير_هيبوثيسيس_طابق": "pyudev.discover.Hypothesis.match",
    "بيوديف_ديسكوفير_هيبوثيسيس_لوكوب": "pyudev.discover.Hypothesis.lookup",
    "بيوديف_ديسكوفير_وراب_استثناء": "pyudev.discover.wrap_exception",
    "بيوديف_كور_كونتيكست": "pyudev.core.Context",
    "بيوديف_كور_كونتيكست_قائمة_ديفيسيس": "pyudev.core.Context.list_devices",
    "بيوديف_كور_ينوميراتور": "pyudev.core.Enumerator",
    "بيوديف_كور_ينوميراتور_طابق": "pyudev.core.Enumerator.match",
    "بيوديف_كور_ينوميراتور_طابق_اتريبوت": "pyudev.core.Enumerator.match_attribute",
    "بيوديف_كور_ينوميراتور_طابق_بارينت": "pyudev.core.Enumerator.match_parent",
    "بيوديف_كور_ينوميراتور_طابق_بروبيرتي": "pyudev.core.Enumerator.match_property",
    "بيوديف_كور_ينوميراتور_طابق_تاج": "pyudev.core.Enumerator.match_tag",
    "بيوديف_كور_ينوميراتور_طابق_سوبسيستيم": "pyudev.core.Enumerator.match_subsystem",
    "بيوديف_كور_ينوميراتور_طابق_سيس_اسم": "pyudev.core.Enumerator.match_sys_name",
    "بيوديف_كور_ينوميراتور_طابق_هل_ينيتياليزيد": "pyudev.core.Enumerator.match_is_initialized",
    "بيوديف_مونيتور_مونيتور": "pyudev.monitor.Monitor",
    "بيوديف_مونيتور_مونيتور_احذف_صفّي": "pyudev.monitor.Monitor.remove_filter",
    "بيوديف_مونيتور_مونيتور_بدء": "pyudev.monitor.Monitor.start",
    "بيوديف_مونيتور_مونيتور_بول": "pyudev.monitor.Monitor.poll",
    "بيوديف_مونيتور_مونيتور_ريسيف_ديفيك": "pyudev.monitor.Monitor.receive_device",
    "بيوديف_مونيتور_مونيتور_صفّي_حسب": "pyudev.monitor.Monitor.filter_by",
    "بيوديف_مونيتور_مونيتور_صفّي_حسب_تاج": "pyudev.monitor.Monitor.filter_by_tag",
    "بيوديف_مونيتور_مونيتور_ضبط_ريسيف_بوفير_حجم": "pyudev.monitor.Monitor.set_receive_buffer_size",
    "بيوديف_مونيتور_مونيتور_فروم_نيتلينك": "pyudev.monitor.Monitor.from_netlink",
    "بيوديف_مونيتور_مونيتور_فيلينو": "pyudev.monitor.Monitor.fileno",
    "بيوديف_مونيتور_مونيتور_وبسيرفير": "pyudev.monitor.MonitorObserver",
    "بيوديف_مونيتور_مونيتور_وبسيرفير_إيقاف": "pyudev.monitor.MonitorObserver.stop",
    "بيوديف_مونيتور_مونيتور_وبسيرفير_بدء": "pyudev.monitor.MonitorObserver.start",
    "بيوديف_مونيتور_مونيتور_وبسيرفير_سيند_إيقاف": "pyudev.monitor.MonitorObserver.send_stop",
    "بيوديف_مونيتور_مونيتور_وبسيرفير_شغّل": "pyudev.monitor.MonitorObserver.run",
    "بيوديف_مونيتور_مونيتور_ينابل_ريسيفينج": "pyudev.monitor.Monitor.enable_receiving",
}

PYUDEV_CONSTS = {
}

IMPORT_MODULES = ['pyudev', 'pyudev.core', 'pyudev.discover', 'pyudev.monitor']
IMPORT_CHECK = r"(?<![\w.])(?:pyudev)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYUDEV_HELP = [
    "# pyudev - مكتبة pyudev للغة APL",
]

_PYUDEV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyudev_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYUDEV_CONSTS:
        return PYUDEV_CONSTS[word]
    if word in PYUDEV_FUNCS:
        return PYUDEV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYUDEV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYUDEV_TOKEN.sub(_pyudev_replace, text)
