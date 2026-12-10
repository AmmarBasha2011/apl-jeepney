"""مولّد تلقائياً — مكتبة jeepney لـ APL.

مكتبة jeepney للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jeepney، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JEEPNEY_FUNCS = {
    "جيبني_اوث_FD_نيجوتياتيون_خطأ": "jeepney.auth.FDNegotiationError",
    "جيبني_اوث_اوثينتيكاتور": "jeepney.auth.Authenticator",
    "جيبني_اوث_اوثينتيكاتور_بروسيس_سطر": "jeepney.auth.Authenticator.process_line",
    "جيبني_اوث_اوثينتيكاتور_بيانات_إلى_سيند": "jeepney.auth.Authenticator.data_to_send",
    "جيبني_اوث_اوثينتيكاتور_فيد": "jeepney.auth.Authenticator.feed",
    "جيبني_اوث_اوثينتيكاتيون_خطأ": "jeepney.auth.AuthenticationError",
    "جيبني_اوث_كلينت_حالة": "jeepney.auth.ClientState",
    "جيبني_اوث_ماك_اوث_انونيماوس": "jeepney.auth.make_auth_anonymous",
    "جيبني_اوث_ماك_اوث_يكستيرنال": "jeepney.auth.make_auth_external",
    "جيبني_بوس_بارس_ادريسيس": "jeepney.bus.parse_addresses",
    "جيبني_بوس_جد_سيستيم_بوس": "jeepney.bus.find_system_bus",
    "جيبني_بوس_جد_سيسيون_بوس": "jeepney.bus.find_session_bus",
    "جيبني_بوس_جلب_بوس": "jeepney.bus.get_bus",
    "جيبني_بوس_جلب_كونيكتابل_ادريسيس": "jeepney.bus.get_connectable_addresses",
    "جيبني_بوس_ميساجيس_D_بوس": "jeepney.bus_messages.DBus",
    "جيبني_بوس_ميساجيس_D_بوس_أضف_طابق": "jeepney.bus_messages.DBus.AddMatch",
    "جيبني_بوس_ميساجيس_D_بوس_احذف_طابق": "jeepney.bus_messages.DBus.RemoveMatch",
    "جيبني_بوس_ميساجيس_D_بوس_اسم_أعلام": "jeepney.bus_messages.DBusNameFlags",
    "جيبني_بوس_ميساجيس_D_بوس_اسم_يملك_ونير": "jeepney.bus_messages.DBus.NameHasOwner",
    "جيبني_بوس_ميساجيس_D_بوس_بدء_سيرفيك_حسب_اسم": "jeepney.bus_messages.DBus.StartServiceByName",
    "جيبني_بوس_ميساجيس_D_بوس_جلب_ادت_اوديت_سيسيون_بيانات": "jeepney.bus_messages.DBus.GetAdtAuditSessionData",
    "جيبني_بوس_ميساجيس_D_بوس_جلب_اسم_ونير": "jeepney.bus_messages.DBus.GetNameOwner",
    "جيبني_بوس_ميساجيس_D_بوس_جلب_كونيكتيون_SE_لينوكس_سيكوريتي_كونتيكست": "jeepney.bus_messages.DBus.GetConnectionSELinuxSecurityContext",
    "جيبني_بوس_ميساجيس_D_بوس_جلب_كونيكتيون_كريدينتيالس": "jeepney.bus_messages.DBus.GetConnectionCredentials",
    "جيبني_بوس_ميساجيس_D_بوس_جلب_كونيكتيون_ونيكس_بروسيس_ID": "jeepney.bus_messages.DBus.GetConnectionUnixProcessID",
    "جيبني_بوس_ميساجيس_D_بوس_جلب_كونيكتيون_ونيكس_وسير": "jeepney.bus_messages.DBus.GetConnectionUnixUser",
    "جيبني_بوس_ميساجيس_D_بوس_جلب_يد": "jeepney.bus_messages.DBus.GetId",
    "جيبني_بوس_ميساجيس_D_بوس_حدّث_اكتيفاتيون_ينفيرونمينت": "jeepney.bus_messages.DBus.UpdateActivationEnvironment",
    "جيبني_بوس_ميساجيس_D_بوس_ريكويست_اسم": "jeepney.bus_messages.DBus.RequestName",
    "جيبني_بوس_ميساجيس_D_بوس_ريلود_إعداد": "jeepney.bus_messages.DBus.ReloadConfig",
    "جيبني_بوس_ميساجيس_D_بوس_ريليس_اسم": "jeepney.bus_messages.DBus.ReleaseName",
    "جيبني_بوس_ميساجيس_D_بوس_قائمة_اكتيفاتابل_ناميس": "jeepney.bus_messages.DBus.ListActivatableNames",
    "جيبني_بوس_ميساجيس_D_بوس_قائمة_كويويد_ونيرس": "jeepney.bus_messages.DBus.ListQueuedOwners",
    "جيبني_بوس_ميساجيس_D_بوس_قائمة_ناميس": "jeepney.bus_messages.DBus.ListNames",
    "جيبني_بوس_ميساجيس_D_بوس_هيلو": "jeepney.bus_messages.DBus.Hello",
    "جيبني_بوس_ميساجيس_إحصاءات": "jeepney.bus_messages.Stats",
    "جيبني_بوس_ميساجيس_إحصاءات_جلب_إحصاءات": "jeepney.bus_messages.Stats.GetStats",
    "جيبني_بوس_ميساجيس_إحصاءات_جلب_كل_طابق_روليس": "jeepney.bus_messages.Stats.GetAllMatchRules",
    "جيبني_بوس_ميساجيس_إحصاءات_جلب_كونيكتيون_إحصاءات": "jeepney.bus_messages.Stats.GetConnectionStats",
    "جيبني_بوس_ميساجيس_طابق_رول": "jeepney.bus_messages.MatchRule",
    "جيبني_بوس_ميساجيس_طابق_رول_أضف_ارج_شرط": "jeepney.bus_messages.MatchRule.add_arg_condition",
    "جيبني_بوس_ميساجيس_طابق_رول_سيرياليس": "jeepney.bus_messages.MatchRule.serialise",
    "جيبني_بوس_ميساجيس_طابق_رول_مطابقات": "jeepney.bus_messages.MatchRule.matches",
    "جيبني_بوس_ميساجيس_مونيتورينج": "jeepney.bus_messages.Monitoring",
    "جيبني_بوس_ميساجيس_مونيتورينج_بيكوم_مونيتور": "jeepney.bus_messages.Monitoring.BecomeMonitor",
    "جيبني_بوس_ونيسكاب": "jeepney.bus.unescape",
    "جيبني_بيندجين_جينيرات_فروم_ملف": "jeepney.bindgen.generate_from_file",
    "جيبني_بيندجين_جينيرات_فروم_ينتروسبيكتيون": "jeepney.bindgen.generate_from_introspection",
    "جيبني_بيندجين_كود_فروم_كسمل": "jeepney.bindgen.code_from_xml",
    "جيبني_بيندجين_ميثود": "jeepney.bindgen.Method",
    "جيبني_بيندجين_ميثود_ماك_كود": "jeepney.bindgen.Method.make_code",
    "جيبني_بيندجين_مين": "jeepney.bindgen.main",
    "جيبني_بيندجين_ينتيرفاك": "jeepney.bindgen.Interface",
    "جيبني_بيندجين_ينتيرفاك_ماك_كود": "jeepney.bindgen.Interface.make_code",
    "جيبني_فدس_فدس_بوف_حجم": "jeepney.fds.fds_buf_size",
    "جيبني_فدس_ملف_ديسكريبتور": "jeepney.fds.FileDescriptor",
    "جيبني_فدس_ملف_ديسكريبتور_أغلق": "jeepney.fds.FileDescriptor.close",
    "جيبني_فدس_ملف_ديسكريبتور_إلى_راو_فد": "jeepney.fds.FileDescriptor.to_raw_fd",
    "جيبني_فدس_ملف_ديسكريبتور_إلى_سوكيت": "jeepney.fds.FileDescriptor.to_socket",
    "جيبني_فدس_ملف_ديسكريبتور_إلى_ملف": "jeepney.fds.FileDescriptor.to_file",
    "جيبني_فدس_ملف_ديسكريبتور_فروم_انكداتا": "jeepney.fds.FileDescriptor.from_ancdata",
    "جيبني_فدس_ملف_ديسكريبتور_فيلينو": "jeepney.fds.FileDescriptor.fileno",
    "جيبني_فدس_نو_FD_خطأ": "jeepney.fds.NoFDError",
    "جيبني_لو_ليفيل_اري": "jeepney.low_level.Array",
    "جيبني_لو_ليفيل_اري_بارس_بيانات": "jeepney.low_level.Array.parse_data",
    "جيبني_لو_ليفيل_اري_سيرياليس": "jeepney.low_level.Array.serialise",
    "جيبني_لو_ليفيل_بادينج": "jeepney.low_level.padding",
    "جيبني_لو_ليفيل_بارس_سيجناتور": "jeepney.low_level.parse_signature",
    "جيبني_لو_ليفيل_بارس_هيدير_فيلدس": "jeepney.low_level.parse_header_fields",
    "جيبني_لو_ليفيل_بارسير": "jeepney.low_level.Parser",
    "جيبني_لو_ليفيل_بارسير_أضف_بيانات": "jeepney.low_level.Parser.add_data",
    "جيبني_لو_ليفيل_بارسير_بايتات_ديسيريد": "jeepney.low_level.Parser.bytes_desired",
    "جيبني_لو_ليفيل_بارسير_جلب_التالي_ميساج": "jeepney.low_level.Parser.get_next_message",
    "جيبني_لو_ليفيل_بارسير_فيد": "jeepney.low_level.Parser.feed",
    "جيبني_لو_ليفيل_بوفير_بيب": "jeepney.low_level.BufferPipe",
    "جيبني_لو_ليفيل_بوفير_بيب_اطّلع": "jeepney.low_level.BufferPipe.peek",
    "جيبني_لو_ليفيل_بوفير_بيب_اقرأ": "jeepney.low_level.BufferPipe.read",
    "جيبني_لو_ليفيل_بوفير_بيب_اكتب": "jeepney.low_level.BufferPipe.write",
    "جيبني_لو_ليفيل_بولين": "jeepney.low_level.Boolean",
    "جيبني_لو_ليفيل_بولين_بارس_بيانات": "jeepney.low_level.Boolean.parse_data",
    "جيبني_لو_ليفيل_ثابت_نوع": "jeepney.low_level.FixedType",
    "جيبني_لو_ليفيل_ثابت_نوع_بارس_بيانات": "jeepney.low_level.FixedType.parse_data",
    "جيبني_لو_ليفيل_ثابت_نوع_سيرياليس": "jeepney.low_level.FixedType.serialise",
    "جيبني_لو_ليفيل_حجم_حد_خطأ": "jeepney.low_level.SizeLimitError",
    "جيبني_لو_ليفيل_ستروكت": "jeepney.low_level.Struct",
    "جيبني_لو_ليفيل_ستروكت_بارس_بيانات": "jeepney.low_level.Struct.parse_data",
    "جيبني_لو_ليفيل_ستروكت_سيرياليس": "jeepney.low_level.Struct.serialise",
    "جيبني_لو_ليفيل_سيرياليس_هيدير_فيلدس": "jeepney.low_level.serialise_header_fields",
    "جيبني_لو_ليفيل_فاريانت": "jeepney.low_level.Variant",
    "جيبني_لو_ليفيل_فاريانت_بارس_بيانات": "jeepney.low_level.Variant.parse_data",
    "جيبني_لو_ليفيل_فاريانت_سيرياليس": "jeepney.low_level.Variant.serialise",
    "جيبني_لو_ليفيل_قاموس_ينتري": "jeepney.low_level.DictEntry",
    "جيبني_لو_ليفيل_كالك_مسج_حجم": "jeepney.low_level.calc_msg_size",
    "جيبني_لو_ليفيل_ملف_ديسكريبتور": "jeepney.low_level.FileDescriptor",
    "جيبني_لو_ليفيل_ملف_ديسكريبتور_بارس_بيانات": "jeepney.low_level.FileDescriptor.parse_data",
    "جيبني_لو_ليفيل_ملف_ديسكريبتور_سيرياليس": "jeepney.low_level.FileDescriptor.serialise",
    "جيبني_لو_ليفيل_ميساج": "jeepney.low_level.Message",
    "جيبني_لو_ليفيل_ميساج_سيرياليس": "jeepney.low_level.Message.serialise",
    "جيبني_لو_ليفيل_ميساج_علم": "jeepney.low_level.MessageFlag",
    "جيبني_لو_ليفيل_ميساج_فروم_بوفير": "jeepney.low_level.Message.from_buffer",
    "جيبني_لو_ليفيل_ميساج_نوع": "jeepney.low_level.MessageType",
    "جيبني_لو_ليفيل_نص_نوع": "jeepney.low_level.StringType",
    "جيبني_لو_ليفيل_نص_نوع_بارس_بيانات": "jeepney.low_level.StringType.parse_data",
    "جيبني_لو_ليفيل_نص_نوع_تشيك_بيانات": "jeepney.low_level.StringType.check_data",
    "جيبني_لو_ليفيل_نص_نوع_سيرياليس": "jeepney.low_level.StringType.serialise",
    "جيبني_لو_ليفيل_هيدير": "jeepney.low_level.Header",
    "جيبني_لو_ليفيل_هيدير_سيرياليس": "jeepney.low_level.Header.serialise",
    "جيبني_لو_ليفيل_هيدير_فروم_بوفير": "jeepney.low_level.Header.from_buffer",
    "جيبني_لو_ليفيل_هيدير_فيلدس": "jeepney.low_level.HeaderFields",
    "جيبني_لو_ليفيل_وبجيكت_مسار_نوع": "jeepney.low_level.ObjectPathType",
    "جيبني_لو_ليفيل_وبجيكت_مسار_نوع_تشيك_بيانات": "jeepney.low_level.ObjectPathType.check_data",
    "جيبني_لو_ليفيل_ينديانيس": "jeepney.low_level.Endianness",
    "جيبني_لو_ليفيل_ينديانيس_دبوس_كود": "jeepney.low_level.Endianness.dbus_code",
    "جيبني_لو_ليفيل_ينديانيس_ستروكت_كود": "jeepney.low_level.Endianness.struct_code",
    "جيبني_ورابيرس_D_بوس_ادريس": "jeepney.wrappers.DBusAddress",
    "جيبني_ورابيرس_D_بوس_ادريس_ويث_ينتيرفاك": "jeepney.wrappers.DBusAddress.with_interface",
    "جيبني_ورابيرس_D_بوس_خطأ_ريسبونس": "jeepney.wrappers.DBusErrorResponse",
    "جيبني_ورابيرس_D_بوس_وبجيكت": "jeepney.wrappers.DBusObject",
    "جيبني_ورابيرس_بروبيرتيس": "jeepney.wrappers.Properties",
    "جيبني_ورابيرس_بروبيرتيس_جلب": "jeepney.wrappers.Properties.get",
    "جيبني_ورابيرس_بروبيرتيس_جلب_كل": "jeepney.wrappers.Properties.get_all",
    "جيبني_ورابيرس_بروبيرتيس_ضبط": "jeepney.wrappers.Properties.set",
    "جيبني_ورابيرس_بروكسي_أساس": "jeepney.wrappers.ProxyBase",
    "جيبني_ورابيرس_تشيك_بوس_اسم": "jeepney.wrappers.check_bus_name",
    "جيبني_ورابيرس_تشيك_ميمبير_اسم": "jeepney.wrappers.check_member_name",
    "جيبني_ورابيرس_تشيك_ينتيرفاك": "jeepney.wrappers.check_interface",
    "جيبني_ورابيرس_جديد_خطأ": "jeepney.wrappers.new_error",
    "جيبني_ورابيرس_جديد_سيجنال": "jeepney.wrappers.new_signal",
    "جيبني_ورابيرس_جديد_ميثود_استدعاء": "jeepney.wrappers.new_method_call",
    "جيبني_ورابيرس_جديد_ميثود_ريتورن": "jeepney.wrappers.new_method_return",
    "جيبني_ورابيرس_جديد_هيدير": "jeepney.wrappers.new_header",
    "جيبني_ورابيرس_ميساج_جينيراتور": "jeepney.wrappers.MessageGenerator",
    "جيبني_ورابيرس_ونوراب_مسج": "jeepney.wrappers.unwrap_msg",
    "جيبني_ورابيرس_ينتروسبيكتابل": "jeepney.wrappers.Introspectable",
    "جيبني_ورابيرس_ينتروسبيكتابل_ينتروسبيكت": "jeepney.wrappers.Introspectable.Introspect",
    "جيبني_يو_اسينسيو_D_بوس_راوتير": "jeepney.io.asyncio.DBusRouter",
    "جيبني_يو_اسينسيو_D_بوس_راوتير_سيند": "jeepney.io.asyncio.DBusRouter.send",
    "جيبني_يو_اسينسيو_D_بوس_راوتير_سيند_اند_جلب_ريبلي": "jeepney.io.asyncio.DBusRouter.send_and_get_reply",
    "جيبني_يو_اسينسيو_D_بوس_راوتير_صفّي": "jeepney.io.asyncio.DBusRouter.filter",
    "جيبني_يو_اسينسيو_D_بوس_كونيكتيون": "jeepney.io.asyncio.DBusConnection",
    "جيبني_يو_اسينسيو_D_بوس_كونيكتيون_أغلق": "jeepney.io.asyncio.DBusConnection.close",
    "جيبني_يو_اسينسيو_D_بوس_كونيكتيون_ريسيف": "jeepney.io.asyncio.DBusConnection.receive",
    "جيبني_يو_اسينسيو_D_بوس_كونيكتيون_سيند": "jeepney.io.asyncio.DBusConnection.send",
    "جيبني_يو_اسينسيو_افتح_دبوس_راوتير": "jeepney.io.asyncio.open_dbus_router",
    "جيبني_يو_اسينسيو_افتح_دبوس_كونيكتيون": "jeepney.io.asyncio.open_dbus_connection",
    "جيبني_يو_اسينسيو_بروكسي": "jeepney.io.asyncio.Proxy",
    "جيبني_يو_بلوكينج_D_بوس_كونيكتيون": "jeepney.io.blocking.DBusConnection",
    "جيبني_يو_بلوكينج_D_بوس_كونيكتيون_أساس": "jeepney.io.blocking.DBusConnectionBase",
    "جيبني_يو_بلوكينج_D_بوس_كونيكتيون_أساس_أغلق": "jeepney.io.blocking.DBusConnectionBase.close",
    "جيبني_يو_بلوكينج_D_بوس_كونيكتيون_ريسيف": "jeepney.io.blocking.DBusConnection.receive",
    "جيبني_يو_بلوكينج_D_بوس_كونيكتيون_ريكف_ميساجيس": "jeepney.io.blocking.DBusConnection.recv_messages",
    "جيبني_يو_بلوكينج_D_بوس_كونيكتيون_ريكف_ونتيل_فيلتيريد": "jeepney.io.blocking.DBusConnection.recv_until_filtered",
    "جيبني_يو_بلوكينج_D_بوس_كونيكتيون_سيند": "jeepney.io.blocking.DBusConnection.send",
    "جيبني_يو_بلوكينج_D_بوس_كونيكتيون_سيند_اند_جلب_ريبلي": "jeepney.io.blocking.DBusConnection.send_and_get_reply",
    "جيبني_يو_بلوكينج_D_بوس_كونيكتيون_سيند_ميساج": "jeepney.io.blocking.DBusConnection.send_message",
    "جيبني_يو_بلوكينج_D_بوس_كونيكتيون_صفّي": "jeepney.io.blocking.DBusConnection.filter",
    "جيبني_يو_بلوكينج_افتح_دبوس_كونيكتيون": "jeepney.io.blocking.open_dbus_connection",
    "جيبني_يو_بلوكينج_بروكسي": "jeepney.io.blocking.Proxy",
    "جيبني_يو_بلوكينج_بريب_سوكيت": "jeepney.io.blocking.prep_socket",
    "جيبني_يو_بلوكينج_مهلة_إلى_موعد_نهائي": "jeepney.io.blocking.timeout_to_deadline",
    "جيبني_يو_بلوكينج_موعد_نهائي_إلى_مهلة": "jeepney.io.blocking.deadline_to_timeout",
    "جيبني_يو_بلوكينج_ونوراب_اقرأ": "jeepney.io.blocking.unwrap_read",
    "جيبني_يو_ثريدينج_D_بوس_راوتير": "jeepney.io.threading.DBusRouter",
    "جيبني_يو_ثريدينج_D_بوس_راوتير_أغلق": "jeepney.io.threading.DBusRouter.close",
    "جيبني_يو_ثريدينج_D_بوس_راوتير_سيند": "jeepney.io.threading.DBusRouter.send",
    "جيبني_يو_ثريدينج_D_بوس_راوتير_سيند_اند_جلب_ريبلي": "jeepney.io.threading.DBusRouter.send_and_get_reply",
    "جيبني_يو_ثريدينج_D_بوس_راوتير_صفّي": "jeepney.io.threading.DBusRouter.filter",
    "جيبني_يو_ثريدينج_D_بوس_كونيكتيون": "jeepney.io.threading.DBusConnection",
    "جيبني_يو_ثريدينج_D_بوس_كونيكتيون_أغلق": "jeepney.io.threading.DBusConnection.close",
    "جيبني_يو_ثريدينج_D_بوس_كونيكتيون_ريسيت_ينتيروبت": "jeepney.io.threading.DBusConnection.reset_interrupt",
    "جيبني_يو_ثريدينج_D_بوس_كونيكتيون_ريسيف": "jeepney.io.threading.DBusConnection.receive",
    "جيبني_يو_ثريدينج_D_بوس_كونيكتيون_سيند": "jeepney.io.threading.DBusConnection.send",
    "جيبني_يو_ثريدينج_D_بوس_كونيكتيون_ينتيروبت": "jeepney.io.threading.DBusConnection.interrupt",
    "جيبني_يو_ثريدينج_افتح_دبوس_راوتير": "jeepney.io.threading.open_dbus_router",
    "جيبني_يو_ثريدينج_افتح_دبوس_كونيكتيون": "jeepney.io.threading.open_dbus_connection",
    "جيبني_يو_ثريدينج_بروكسي": "jeepney.io.threading.Proxy",
    "جيبني_يو_ثريدينج_ريسيف_ستوبيد": "jeepney.io.threading.ReceiveStopped",
    "جيبني_يو_كومون_تشيك_ريبليابل": "jeepney.io.common.check_replyable",
    "جيبني_يو_كومون_راوتير_كلوسيد": "jeepney.io.common.RouterClosed",
    "جيبني_يو_كومون_ريبلي_ماتشير": "jeepney.io.common.ReplyMatcher",
    "جيبني_يو_كومون_ريبلي_ماتشير_أسقط_كل": "jeepney.io.common.ReplyMatcher.drop_all",
    "جيبني_يو_كومون_ريبلي_ماتشير_ديسباتش": "jeepney.io.common.ReplyMatcher.dispatch",
    "جيبني_يو_كومون_ريبلي_ماتشير_كاتش": "jeepney.io.common.ReplyMatcher.catch",
    "جيبني_يو_كومون_صفّي_هاندل": "jeepney.io.common.FilterHandle",
    "جيبني_يو_كومون_صفّي_هاندل_أغلق": "jeepney.io.common.FilterHandle.close",
    "جيبني_يو_كومون_ميساج_فيلتيرس": "jeepney.io.common.MessageFilters",
    "جيبني_يو_كومون_ميساج_فيلتيرس_مطابقات": "jeepney.io.common.MessageFilters.matches",
}

JEEPNEY_CONSTS = {
    "جيبني_اوث_BEGIN": "jeepney.auth.BEGIN",
    "جيبني_اوث_نيجوتيات_UNIX_FD": "jeepney.auth.NEGOTIATE_UNIX_FD",
    "جيبني_بيندجين_مودول_تيمبلات": "jeepney.bindgen.MODULE_TEMPLATE",
    "جيبني_بيندجين_ينتيرفاك_CLASS_تيمبلات": "jeepney.bindgen.INTERFACE_CLASS_TEMPLATE",
    "جيبني_يو_اسينسيو_BEGIN": "jeepney.io.asyncio.BEGIN",
    "جيبني_يو_بلوكينج_BEGIN": "jeepney.io.blocking.BEGIN",
    "جيبني_يو_بلوكينج_EVENT_READ": "jeepney.io.blocking.EVENT_READ",
    "جيبني_يو_بلوكينج_يكونريسيت": "jeepney.io.blocking.ECONNRESET",
    "جيبني_يو_ثريدينج_EVENT_READ": "jeepney.io.threading.EVENT_READ",
}

IMPORT_MODULES = ['jeepney', 'jeepney.auth', 'jeepney.bindgen', 'jeepney.bus', 'jeepney.bus_messages', 'jeepney.fds', 'jeepney.io.asyncio', 'jeepney.io.blocking', 'jeepney.io.common', 'jeepney.io.threading', 'jeepney.low_level', 'jeepney.wrappers']
IMPORT_CHECK = r"(?<![\w.])(?:jeepney)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JEEPNEY_HELP = [
    "# jeepney - مكتبة jeepney للغة APL",
]

_JEEPNEY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jeepney_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JEEPNEY_CONSTS:
        return JEEPNEY_CONSTS[word]
    if word in JEEPNEY_FUNCS:
        return JEEPNEY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JEEPNEY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JEEPNEY_TOKEN.sub(_jeepney_replace, text)
