"""مولّد تلقائياً — مكتبة aie2e لـ APL.

مكتبة aie2e للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aie2e، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIE2E_FUNCS = {
    "مكتبة_بروسير_تيست_رونير_جلب_اجينت": "aie2e.browser_test_runner.get_agent",
    "مكتبة_بروسير_تيست_رونير_جلب_ينيتيال_اكتيونس": "aie2e.browser_test_runner.get_initial_actions",
    "مكتبة_بروسير_تيست_رونير_شغّل_تيست_سيسيون": "aie2e.browser_test_runner.run_test_session",
    "مكتبة_تيست_موديلس_تيست_اكتيون": "aie2e.test_models.TestAction",
    "مكتبة_تيست_موديلس_تيست_سيسيون": "aie2e.test_models.TestSession",
    "مكتبة_تيست_موديلس_تيست_سيسيون_معلومات": "aie2e.test_models.TestSessionInfo",
    "مكتبة_تيست_موديلس_تيست_سيسيون_نتيجة": "aie2e.test_models.TestSessionResult",
    "مكتبة_تيست_موديلس_تيست_كاس": "aie2e.test_models.TestCase",
    "مكتبة_تيست_موديلس_تيست_كاس_معلومات": "aie2e.test_models.TestCaseInfo",
    "مكتبة_تيست_موديلس_تيست_كاس_نتيجة": "aie2e.test_models.TestCaseResult",
    "مكتبة_مكب_سيرفير_شغّل_تيست_سيسيون_تول": "aie2e.mcp_server.run_test_session_tool",
    "مكتبة_مكب_سيرفير_شغّل_تيست_كاس_تول": "aie2e.mcp_server.run_test_case_tool",
    "مكتبة_مكب_سيرفير_كونفيجور_تسجيل": "aie2e.mcp_server.configure_logging",
    "مكتبة_مكب_سيرفير_مين": "aie2e.mcp_server.main",
}

AIE2E_CONSTS = {
    "مكتبة_بروسير_تيست_رونير_افتراضي_TEST_AGENT_سيستيم_ميساج": "aie2e.browser_test_runner.DEFAULT_TEST_AGENT_SYSTEM_MESSAGE",
    "مكتبة_بروسير_تيست_رونير_افتراضي_فيوبورت_WIDTH": "aie2e.browser_test_runner.DEFAULT_VIEWPORT_WIDTH",
    "مكتبة_بروسير_تيست_رونير_افتراضي_فيوبورت_هيغت": "aie2e.browser_test_runner.DEFAULT_VIEWPORT_HEIGHT",
    "مكتبة_كونستانتس_افتراضي_TEST_AGENT_سيستيم_ميساج": "aie2e.constants.DEFAULT_TEST_AGENT_SYSTEM_MESSAGE",
    "مكتبة_كونستانتس_افتراضي_فيوبورت_WIDTH": "aie2e.constants.DEFAULT_VIEWPORT_WIDTH",
    "مكتبة_كونستانتس_افتراضي_فيوبورت_هيغت": "aie2e.constants.DEFAULT_VIEWPORT_HEIGHT",
}

IMPORT_MODULES = ['aie2e', 'aie2e.browser_test_runner', 'aie2e.constants', 'aie2e.mcp_server', 'aie2e.test_models']
IMPORT_CHECK = r"(?<![\w.])(?:aie2e)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIE2E_HELP = [
    "# aie2e - مكتبة aie2e للغة APL",
]

_AIE2E_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aie2e_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIE2E_CONSTS:
        return AIE2E_CONSTS[word]
    if word in AIE2E_FUNCS:
        return AIE2E_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIE2E_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIE2E_TOKEN.sub(_aie2e_replace, text)
