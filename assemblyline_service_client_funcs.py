"""مولّد تلقائياً — مكتبة assemblyline_service_client لـ APL.

مكتبة assemblyline_service_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية assemblyline_service_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASSEMBLYLINE_SERVICE_CLIENT_FUNCS = {
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير": "assemblyline_service_client.task_handler.TaskHandler",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_إيقاف": "assemblyline_service_client.task_handler.TaskHandler.stop",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_بدء": "assemblyline_service_client.task_handler.TaskHandler.start",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_تري_شغّل": "assemblyline_service_client.task_handler.TaskHandler.try_run",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_جلب_تاسك": "assemblyline_service_client.task_handler.TaskHandler.get_task",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_حدّث_سيرفيك_مانيفيست": "assemblyline_service_client.task_handler.TaskHandler.update_service_manifest",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_حمّل_سيرفيك_مانيفيست": "assemblyline_service_client.task_handler.TaskHandler.load_service_manifest",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_دونلود_ملف": "assemblyline_service_client.task_handler.TaskHandler.download_file",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_ريكويست_ويث_ريتريس": "assemblyline_service_client.task_handler.TaskHandler.request_with_retries",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_كلينوب_وركينج_ديريكتوري": "assemblyline_service_client.task_handler.TaskHandler.cleanup_working_directory",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_كونيكت_بيبيس": "assemblyline_service_client.task_handler.TaskHandler.connect_pipes",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_هاندل_تاسك_خطأ": "assemblyline_service_client.task_handler.TaskHandler.handle_task_error",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_هاندل_تاسك_نتيجة": "assemblyline_service_client.task_handler.TaskHandler.handle_task_result",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_هاندل_سيرفيك_كراش": "assemblyline_service_client.task_handler.TaskHandler.handle_service_crash",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_تاسك_هاندلير_ينيتياليز_سيرفيك": "assemblyline_service_client.task_handler.TaskHandler.initialize_service",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_سيرفيك_سيرفير_استثناء": "assemblyline_service_client.task_handler.ServiceServerException",
}

ASSEMBLYLINE_SERVICE_CLIENT_CONSTS = {
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_FILE_ريكويست_مهلة": "assemblyline_service_client.task_handler.FILE_REQUEST_TIMEOUT",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_TASK_ريكويست_مهلة": "assemblyline_service_client.task_handler.TASK_REQUEST_TIMEOUT",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_TASK_كومبليت_LIMIT": "assemblyline_service_client.task_handler.TASK_COMPLETE_LIMIT",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_افتراضي_API_KEY": "assemblyline_service_client.task_handler.DEFAULT_API_KEY",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_افتراضي_ريكويست_مهلة": "assemblyline_service_client.task_handler.DEFAULT_REQUEST_TIMEOUT",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_سوبورتيد_API": "assemblyline_service_client.task_handler.SUPPORTED_API",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_سيرفيك_READY_PATH": "assemblyline_service_client.task_handler.SERVICE_READY_PATH",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_شا256_REGEX_باتيرن": "assemblyline_service_client.task_handler.SHA256_REGEX_PATTERN",
    "اسيمبليلين_سيرفيك_كلينت_تاسك_هاندلير_شوتدون_ثوانٍ_LIMIT": "assemblyline_service_client.task_handler.SHUTDOWN_SECONDS_LIMIT",
}

IMPORT_MODULES = ['assemblyline_service_client', 'assemblyline_service_client.task_handler']
IMPORT_CHECK = r"(?<![\w.])(?:assemblyline_service_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASSEMBLYLINE_SERVICE_CLIENT_HELP = [
    "# assemblyline_service_client - مكتبة assemblyline_service_client للغة APL",
]

_ASSEMBLYLINE_SERVICE_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _assemblyline_service_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASSEMBLYLINE_SERVICE_CLIENT_CONSTS:
        return ASSEMBLYLINE_SERVICE_CLIENT_CONSTS[word]
    if word in ASSEMBLYLINE_SERVICE_CLIENT_FUNCS:
        return ASSEMBLYLINE_SERVICE_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASSEMBLYLINE_SERVICE_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASSEMBLYLINE_SERVICE_CLIENT_TOKEN.sub(_assemblyline_service_client_replace, text)
