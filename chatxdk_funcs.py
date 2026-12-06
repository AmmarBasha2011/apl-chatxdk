"""مولّد تلقائياً — مكتبة chatxdk لـ APL.

مكتبة chat_xdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chat_xdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHATXDK_FUNCS = {
    "تشات_كسدك_استدعاء_إلى_اكتيون": "chat_xdk.CallToAction",
    "تشات_كسدك_اكتيون_سيجناتور": "chat_xdk.ActionSignature",
    "تشات_كسدك_بارس_خطأ": "chat_xdk.ParseError",
    "تشات_كسدك_بريباريد_اكتيون": "chat_xdk.PreparedAction",
    "تشات_كسدك_بريباريد_جمّع_ميتاداتا_تشانج": "chat_xdk.PreparedGroupMetadataChange",
    "تشات_كسدك_بريباريد_كونفيرساتيون_تشانج": "chat_xdk.PreparedConversationChange",
    "تشات_كسدك_بوبليك_مفتاح_ريكورد": "chat_xdk.PublicKeyRecord",
    "تشات_كسدك_بوبليك_مفتاح_ينبوت": "chat_xdk.PublicKeyInput",
    "تشات_كسدك_تشات": "chat_xdk.Chat",
    "تشات_كسدك_تشات_احذف_اسينك": "chat_xdk.Chat.delete_async",
    "تشات_كسدك_تشات_بريبار_جمّع_إنشاء": "chat_xdk.Chat.prepare_group_create",
    "تشات_كسدك_تشات_بريبار_جمّع_ميمبيرس_احذف": "chat_xdk.Chat.prepare_group_members_remove",
    "تشات_كسدك_تشات_بريبار_جمّع_ميمبيرس_تشانج": "chat_xdk.Chat.prepare_group_members_change",
    "تشات_كسدك_تشات_بريبار_كونفيرساتيون_مفتاح_تشانج": "chat_xdk.Chat.prepare_conversation_key_change",
    "تشات_كسدك_تشات_تشانج_بين_اسينك": "chat_xdk.Chat.change_pin_async",
    "تشات_كسدك_تشات_ديكريبت_يفينتس": "chat_xdk.Chat.decrypt_events",
    "تشات_كسدك_تشات_سيتوب_اسينك": "chat_xdk.Chat.setup_async",
    "تشات_كسدك_تشات_ضبط_ريسولف_بوبليك_مفاتيح": "chat_xdk.Chat.set_resolve_public_keys",
    "تشات_كسدك_تشات_كسدك_خطأ": "chat_xdk.ChatXdkError",
    "تشات_كسدك_تشات_ونلوك_اسينك": "chat_xdk.Chat.unlock_async",
    "تشات_كسدك_جمّع_نص": "chat_xdk.GroupText",
    "تشات_كسدك_جويسيبوكس_خطأ": "chat_xdk.JuiceboxError",
    "تشات_كسدك_ديكريبت_يفينتس_نتيجة": "chat_xdk.DecryptEventsResult",
    "تشات_كسدك_ديكريبتيد_يفينت": "chat_xdk.DecryptedEvent",
    "تشات_كسدك_ديكريبتيون_خطأ": "chat_xdk.DecryptionError",
    "تشات_كسدك_ريجيكتيد_سيجنينج_مفتاح": "chat_xdk.RejectedSigningKey",
    "تشات_كسدك_سكرين_كابتور_تشانج": "chat_xdk.ScreenCaptureChange",
    "تشات_كسدك_سيجنينج_مفتاح_ينتري": "chat_xdk.SigningKeyEntry",
    "تشات_كسدك_فيريفيكاتيون_خطأ": "chat_xdk.VerificationError",
    "تشات_كسدك_كونفيرساتيون_بارتيسيبانت_مفتاح": "chat_xdk.ConversationParticipantKey",
    "تشات_كسدك_كونفيرساتيون_مفتاح_نتيجة": "chat_xdk.ConversationKeyResult",
    "تشات_كسدك_كويك_ريبلي": "chat_xdk.QuickReply",
    "تشات_كسدك_كويك_ريبلي_خيار": "chat_xdk.QuickReplyOption",
    "تشات_كسدك_كويك_ريبلي_خيارات_ريسبونس": "chat_xdk.QuickReplyOptionsResponse",
    "تشات_كسدك_كويك_ريبلي_خيارات_ريكويست": "chat_xdk.QuickReplyOptionsRequest",
    "تشات_كسدك_كويك_ريبلي_ريسبونس": "chat_xdk.QuickReplyResponse",
    "تشات_كسدك_كويك_ريبلي_ريكويست": "chat_xdk.QuickReplyRequest",
    "تشات_كسدك_ميساج_يفينت_سيجناتور": "chat_xdk.MessageEventSignature",
    "تشات_كسدك_ميسينج_سيجنينج_مفتاح": "chat_xdk.MissingSigningKey",
    "تشات_كسدك_ونديكريبتابل_مفتاح_تشانج": "chat_xdk.UndecryptableKeyChange",
    "تشات_كسدك_ونفيريفيد_مفتاح_تشانج": "chat_xdk.UnverifiedKeyChange",
    "تشات_كسدك_ينفاليد_بين_خطأ": "chat_xdk.InvalidPinError",
    "تشات_كسدك_ينفاليد_حالة_خطأ": "chat_xdk.InvalidStateError",
    "تشات_كسدك_ينفاليد_ينبوت_خطأ": "chat_xdk.InvalidInputError",
}

CHATXDK_CONSTS = {
}

IMPORT_MODULES = ['chat_xdk']
IMPORT_CHECK = r"(?<![\w.])(?:chat_xdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHATXDK_HELP = [
    "# chatxdk - مكتبة chat_xdk للغة APL",
]

_CHATXDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chatxdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHATXDK_CONSTS:
        return CHATXDK_CONSTS[word]
    if word in CHATXDK_FUNCS:
        return CHATXDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHATXDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHATXDK_TOKEN.sub(_chatxdk_replace, text)
