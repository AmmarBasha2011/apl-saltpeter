"""مولّد تلقائياً — مكتبة saltpeter لـ APL.

مكتبة saltpeter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية saltpeter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SALTPETER_FUNCS = {
    "سالتبيتير_غلاف_شغّل_كوماند_اند_تدفق": "saltpeter.wrapper.run_command_and_stream",
    "سالتبيتير_غلاف_مين": "saltpeter.wrapper.main",
    "سالتبيتير_ماتشينيس_يندبوينت_بدء_ويبسوكيت_سيرفير": "saltpeter.machines_endpoint.start_websocket_server",
    "سالتبيتير_ماتشينيس_يندبوينت_ويب_سوكيت_جوب_سيرفير": "saltpeter.machines_endpoint.WebSocketJobServer",
    "سالتبيتير_ماتشينيس_يندبوينت_ويب_سوكيت_جوب_سيرفير_بدء_سيرفير": "saltpeter.machines_endpoint.WebSocketJobServer.start_server",
    "سالتبيتير_ماتشينيس_يندبوينت_ويب_سوكيت_جوب_سيرفير_تشيك_كوماندس": "saltpeter.machines_endpoint.WebSocketJobServer.check_commands",
    "سالتبيتير_ماتشينيس_يندبوينت_ويب_سوكيت_جوب_سيرفير_ديبوج_برينت": "saltpeter.machines_endpoint.WebSocketJobServer.debug_print",
    "سالتبيتير_ماتشينيس_يندبوينت_ويب_سوكيت_جوب_سيرفير_سيند_حالة_حدّث": "saltpeter.machines_endpoint.WebSocketJobServer.send_state_update",
    "سالتبيتير_ماتشينيس_يندبوينت_ويب_سوكيت_جوب_سيرفير_شغّل": "saltpeter.machines_endpoint.WebSocketJobServer.run",
    "سالتبيتير_ماتشينيس_يندبوينت_ويب_سوكيت_جوب_سيرفير_هاندل_كلينت": "saltpeter.machines_endpoint.WebSocketJobServer.handle_client",
    "سالتبيتير_مين_بارسيكرون": "saltpeter.main.parsecron",
    "سالتبيتير_مين_بروسيس_غلاف_ريسولتس": "saltpeter.main.process_wrapper_results",
    "سالتبيتير_مين_بروسيس_كارياج_ريتورنس": "saltpeter.main.process_carriage_returns",
    "سالتبيتير_مين_بروسيستارت": "saltpeter.main.processstart",
    "سالتبيتير_مين_بروسيسريسولتس": "saltpeter.main.processresults",
    "سالتبيتير_مين_بروسيسريسولتس_ويبسوكيت": "saltpeter.main.processresults_websocket",
    "سالتبيتير_مين_جيتيميلين": "saltpeter.main.gettimeline",
    "سالتبيتير_مين_ديبوج_برينت": "saltpeter.main.debug_print",
    "سالتبيتير_مين_ديبوجلوج": "saltpeter.main.debuglog",
    "سالتبيتير_مين_ريدكونفيج": "saltpeter.main.readconfig",
    "سالتبيتير_مين_سجل": "saltpeter.main.log",
    "سالتبيتير_مين_شغّل": "saltpeter.main.run",
    "سالتبيتير_مين_مين": "saltpeter.main.main",
    "سالتبيتير_مين_هاندل_غلاف_فيلور": "saltpeter.main.handle_wrapper_failure",
    "سالتبيتير_وي_يندبوينت_UI_يندبوينت": "saltpeter.ui_endpoint.UIEndpoint",
    "سالتبيتير_وي_يندبوينت_UI_يندبوينت_بدء_سيرفيرس": "saltpeter.ui_endpoint.UIEndpoint.start_servers",
    "سالتبيتير_وي_يندبوينت_UI_يندبوينت_برودكاست_وبداتيس": "saltpeter.ui_endpoint.UIEndpoint.broadcast_updates",
    "سالتبيتير_وي_يندبوينت_UI_يندبوينت_ديبوج_برينت": "saltpeter.ui_endpoint.UIEndpoint.debug_print",
    "سالتبيتير_وي_يندبوينت_UI_يندبوينت_سيند_بيانات_هتب": "saltpeter.ui_endpoint.UIEndpoint.send_data_http",
    "سالتبيتير_وي_يندبوينت_UI_يندبوينت_شغّل": "saltpeter.ui_endpoint.UIEndpoint.run",
    "سالتبيتير_وي_يندبوينت_UI_يندبوينت_هاندل_إعداد": "saltpeter.ui_endpoint.UIEndpoint.handle_config",
    "سالتبيتير_وي_يندبوينت_UI_يندبوينت_هاندل_تيميلين": "saltpeter.ui_endpoint.UIEndpoint.handle_timeline",
    "سالتبيتير_وي_يندبوينت_UI_يندبوينت_هاندل_خيارات": "saltpeter.ui_endpoint.UIEndpoint.handle_options",
    "سالتبيتير_وي_يندبوينت_UI_يندبوينت_هاندل_رونينج": "saltpeter.ui_endpoint.UIEndpoint.handle_running",
    "سالتبيتير_وي_يندبوينت_UI_يندبوينت_هاندل_فيرسيون": "saltpeter.ui_endpoint.UIEndpoint.handle_version",
    "سالتبيتير_وي_يندبوينت_UI_يندبوينت_هاندل_ويبسوكيت_هتب": "saltpeter.ui_endpoint.UIEndpoint.handle_websocket_http",
    "سالتبيتير_وي_يندبوينت_بدء": "saltpeter.ui_endpoint.start",
}

SALTPETER_CONSTS = {
}

IMPORT_MODULES = ['saltpeter', 'saltpeter.machines_endpoint', 'saltpeter.main', 'saltpeter.ui_endpoint', 'saltpeter.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:saltpeter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SALTPETER_HELP = [
    "# saltpeter - مكتبة saltpeter للغة APL",
]

_SALTPETER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _saltpeter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SALTPETER_CONSTS:
        return SALTPETER_CONSTS[word]
    if word in SALTPETER_FUNCS:
        return SALTPETER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SALTPETER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SALTPETER_TOKEN.sub(_saltpeter_replace, text)
