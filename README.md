Last updated: 2026-12-04

# مكتبة pyudev للغة APL

مكتبة pyudev للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyudev`.

## التثبيت

```
عمار مكتبة تحميل pyudev
```

أو من داخل مشروعك:

```apl
استورد pyudev
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyudev`، فلازم تكون متسطبة:

```
pip install pyudev
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 52، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيوديف_ديسكوفير_ديسكوفيري` | `pyudev.discover.Discovery` | دالة |
| `بيوديف_ديسكوفير_ديسكوفيري_جلب_ديفيسيس` | `pyudev.discover.Discovery.get_devices` | دالة |
| `بيوديف_ديسكوفير_ديسكوفيري_سيتوب` | `pyudev.discover.Discovery.setup` | دالة |
| `بيوديف_ديسكوفير_ديفيك_اسم_هيبوثيسيس` | `pyudev.discover.DeviceNameHypothesis` | دالة |
| `بيوديف_ديسكوفير_ديفيك_اسم_هيبوثيسيس_جد_سوبسيستيمس` | `pyudev.discover.DeviceNameHypothesis.find_subsystems` | دالة |
| `بيوديف_ديسكوفير_ديفيك_اسم_هيبوثيسيس_طابق` | `pyudev.discover.DeviceNameHypothesis.match` | دالة |
| `بيوديف_ديسكوفير_ديفيك_اسم_هيبوثيسيس_لوكوب` | `pyudev.discover.DeviceNameHypothesis.lookup` | دالة |
| `بيوديف_ديسكوفير_ديفيك_رقم_هيبوثيسيس` | `pyudev.discover.DeviceNumberHypothesis` | دالة |
| `بيوديف_ديسكوفير_ديفيك_رقم_هيبوثيسيس_جد_سوبسيستيمس` | `pyudev.discover.DeviceNumberHypothesis.find_subsystems` | دالة |
| `بيوديف_ديسكوفير_ديفيك_رقم_هيبوثيسيس_طابق` | `pyudev.discover.DeviceNumberHypothesis.match` | دالة |
| `بيوديف_ديسكوفير_ديفيك_رقم_هيبوثيسيس_لوكوب` | `pyudev.discover.DeviceNumberHypothesis.lookup` | دالة |
| `بيوديف_ديسكوفير_ديفيك_مسار_هيبوثيسيس` | `pyudev.discover.DevicePathHypothesis` | دالة |
| `بيوديف_ديسكوفير_ديفيك_مسار_هيبوثيسيس_طابق` | `pyudev.discover.DevicePathHypothesis.match` | دالة |
| `بيوديف_ديسكوفير_ديفيك_مسار_هيبوثيسيس_لوكوب` | `pyudev.discover.DevicePathHypothesis.lookup` | دالة |
| `بيوديف_ديسكوفير_ديفيك_ملف_هيبوثيسيس` | `pyudev.discover.DeviceFileHypothesis` | دالة |
| `بيوديف_ديسكوفير_ديفيك_ملف_هيبوثيسيس_جلب_لينك_ديرس` | `pyudev.discover.DeviceFileHypothesis.get_link_dirs` | دالة |
| `بيوديف_ديسكوفير_ديفيك_ملف_هيبوثيسيس_سيتوب` | `pyudev.discover.DeviceFileHypothesis.setup` | دالة |
| `بيوديف_ديسكوفير_ديفيك_ملف_هيبوثيسيس_طابق` | `pyudev.discover.DeviceFileHypothesis.match` | دالة |
| `بيوديف_ديسكوفير_ديفيك_ملف_هيبوثيسيس_لوكوب` | `pyudev.discover.DeviceFileHypothesis.lookup` | دالة |
| `بيوديف_ديسكوفير_هيبوثيسيس` | `pyudev.discover.Hypothesis` | دالة |
| `بيوديف_ديسكوفير_هيبوثيسيس_جلب_ديفيسيس` | `pyudev.discover.Hypothesis.get_devices` | دالة |
| `بيوديف_ديسكوفير_هيبوثيسيس_سيتوب` | `pyudev.discover.Hypothesis.setup` | دالة |
| `بيوديف_ديسكوفير_هيبوثيسيس_طابق` | `pyudev.discover.Hypothesis.match` | دالة |
| `بيوديف_ديسكوفير_هيبوثيسيس_لوكوب` | `pyudev.discover.Hypothesis.lookup` | دالة |
| `بيوديف_ديسكوفير_وراب_استثناء` | `pyudev.discover.wrap_exception` | دالة |
| `بيوديف_كور_كونتيكست` | `pyudev.core.Context` | دالة |
| `بيوديف_كور_كونتيكست_قائمة_ديفيسيس` | `pyudev.core.Context.list_devices` | دالة |
| `بيوديف_كور_ينوميراتور` | `pyudev.core.Enumerator` | دالة |
| `بيوديف_كور_ينوميراتور_طابق` | `pyudev.core.Enumerator.match` | دالة |
| `بيوديف_كور_ينوميراتور_طابق_اتريبوت` | `pyudev.core.Enumerator.match_attribute` | دالة |
| `بيوديف_كور_ينوميراتور_طابق_بارينت` | `pyudev.core.Enumerator.match_parent` | دالة |
| `بيوديف_كور_ينوميراتور_طابق_بروبيرتي` | `pyudev.core.Enumerator.match_property` | دالة |
| `بيوديف_كور_ينوميراتور_طابق_تاج` | `pyudev.core.Enumerator.match_tag` | دالة |
| `بيوديف_كور_ينوميراتور_طابق_سوبسيستيم` | `pyudev.core.Enumerator.match_subsystem` | دالة |
| `بيوديف_كور_ينوميراتور_طابق_سيس_اسم` | `pyudev.core.Enumerator.match_sys_name` | دالة |
| `بيوديف_كور_ينوميراتور_طابق_هل_ينيتياليزيد` | `pyudev.core.Enumerator.match_is_initialized` | دالة |
| `بيوديف_مونيتور_مونيتور` | `pyudev.monitor.Monitor` | دالة |
| `بيوديف_مونيتور_مونيتور_احذف_صفّي` | `pyudev.monitor.Monitor.remove_filter` | دالة |
| `بيوديف_مونيتور_مونيتور_بدء` | `pyudev.monitor.Monitor.start` | دالة |
| `بيوديف_مونيتور_مونيتور_بول` | `pyudev.monitor.Monitor.poll` | دالة |
| `بيوديف_مونيتور_مونيتور_ريسيف_ديفيك` | `pyudev.monitor.Monitor.receive_device` | دالة |
| `بيوديف_مونيتور_مونيتور_صفّي_حسب` | `pyudev.monitor.Monitor.filter_by` | دالة |
| `بيوديف_مونيتور_مونيتور_صفّي_حسب_تاج` | `pyudev.monitor.Monitor.filter_by_tag` | دالة |
| `بيوديف_مونيتور_مونيتور_ضبط_ريسيف_بوفير_حجم` | `pyudev.monitor.Monitor.set_receive_buffer_size` | دالة |
| `بيوديف_مونيتور_مونيتور_فروم_نيتلينك` | `pyudev.monitor.Monitor.from_netlink` | دالة |
| `بيوديف_مونيتور_مونيتور_فيلينو` | `pyudev.monitor.Monitor.fileno` | دالة |
| `بيوديف_مونيتور_مونيتور_وبسيرفير` | `pyudev.monitor.MonitorObserver` | دالة |
| `بيوديف_مونيتور_مونيتور_وبسيرفير_إيقاف` | `pyudev.monitor.MonitorObserver.stop` | دالة |
| `بيوديف_مونيتور_مونيتور_وبسيرفير_بدء` | `pyudev.monitor.MonitorObserver.start` | دالة |
| `بيوديف_مونيتور_مونيتور_وبسيرفير_سيند_إيقاف` | `pyudev.monitor.MonitorObserver.send_stop` | دالة |
| `بيوديف_مونيتور_مونيتور_وبسيرفير_شغّل` | `pyudev.monitor.MonitorObserver.run` | دالة |
| `بيوديف_مونيتور_مونيتور_ينابل_ريسيفينج` | `pyudev.monitor.Monitor.enable_receiving` | دالة |
