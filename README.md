# مكتبة chatxdk للغة APL

مكتبة chat_xdk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `chat_xdk`.

## التثبيت

```
عمار مكتبة تحميل chatxdk
```

أو من داخل مشروعك:

```apl
استورد chat_xdk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `chat_xdk`، فلازم تكون متسطبة:

```
pip install chatxdk
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 44، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تشات_كسدك_استدعاء_إلى_اكتيون` | `chat_xdk.CallToAction` | دالة |
| `تشات_كسدك_اكتيون_سيجناتور` | `chat_xdk.ActionSignature` | دالة |
| `تشات_كسدك_بارس_خطأ` | `chat_xdk.ParseError` | دالة |
| `تشات_كسدك_بريباريد_اكتيون` | `chat_xdk.PreparedAction` | دالة |
| `تشات_كسدك_بريباريد_جمّع_ميتاداتا_تشانج` | `chat_xdk.PreparedGroupMetadataChange` | دالة |
| `تشات_كسدك_بريباريد_كونفيرساتيون_تشانج` | `chat_xdk.PreparedConversationChange` | دالة |
| `تشات_كسدك_بوبليك_مفتاح_ريكورد` | `chat_xdk.PublicKeyRecord` | دالة |
| `تشات_كسدك_بوبليك_مفتاح_ينبوت` | `chat_xdk.PublicKeyInput` | دالة |
| `تشات_كسدك_تشات` | `chat_xdk.Chat` | دالة |
| `تشات_كسدك_تشات_احذف_اسينك` | `chat_xdk.Chat.delete_async` | دالة |
| `تشات_كسدك_تشات_بريبار_جمّع_إنشاء` | `chat_xdk.Chat.prepare_group_create` | دالة |
| `تشات_كسدك_تشات_بريبار_جمّع_ميمبيرس_احذف` | `chat_xdk.Chat.prepare_group_members_remove` | دالة |
| `تشات_كسدك_تشات_بريبار_جمّع_ميمبيرس_تشانج` | `chat_xdk.Chat.prepare_group_members_change` | دالة |
| `تشات_كسدك_تشات_بريبار_كونفيرساتيون_مفتاح_تشانج` | `chat_xdk.Chat.prepare_conversation_key_change` | دالة |
| `تشات_كسدك_تشات_تشانج_بين_اسينك` | `chat_xdk.Chat.change_pin_async` | دالة |
| `تشات_كسدك_تشات_ديكريبت_يفينتس` | `chat_xdk.Chat.decrypt_events` | دالة |
| `تشات_كسدك_تشات_سيتوب_اسينك` | `chat_xdk.Chat.setup_async` | دالة |
| `تشات_كسدك_تشات_ضبط_ريسولف_بوبليك_مفاتيح` | `chat_xdk.Chat.set_resolve_public_keys` | دالة |
| `تشات_كسدك_تشات_كسدك_خطأ` | `chat_xdk.ChatXdkError` | دالة |
| `تشات_كسدك_تشات_ونلوك_اسينك` | `chat_xdk.Chat.unlock_async` | دالة |
| `تشات_كسدك_جمّع_نص` | `chat_xdk.GroupText` | دالة |
| `تشات_كسدك_جويسيبوكس_خطأ` | `chat_xdk.JuiceboxError` | دالة |
| `تشات_كسدك_ديكريبت_يفينتس_نتيجة` | `chat_xdk.DecryptEventsResult` | دالة |
| `تشات_كسدك_ديكريبتيد_يفينت` | `chat_xdk.DecryptedEvent` | دالة |
| `تشات_كسدك_ديكريبتيون_خطأ` | `chat_xdk.DecryptionError` | دالة |
| `تشات_كسدك_ريجيكتيد_سيجنينج_مفتاح` | `chat_xdk.RejectedSigningKey` | دالة |
| `تشات_كسدك_سكرين_كابتور_تشانج` | `chat_xdk.ScreenCaptureChange` | دالة |
| `تشات_كسدك_سيجنينج_مفتاح_ينتري` | `chat_xdk.SigningKeyEntry` | دالة |
| `تشات_كسدك_فيريفيكاتيون_خطأ` | `chat_xdk.VerificationError` | دالة |
| `تشات_كسدك_كونفيرساتيون_بارتيسيبانت_مفتاح` | `chat_xdk.ConversationParticipantKey` | دالة |
| `تشات_كسدك_كونفيرساتيون_مفتاح_نتيجة` | `chat_xdk.ConversationKeyResult` | دالة |
| `تشات_كسدك_كويك_ريبلي` | `chat_xdk.QuickReply` | دالة |
| `تشات_كسدك_كويك_ريبلي_خيار` | `chat_xdk.QuickReplyOption` | دالة |
| `تشات_كسدك_كويك_ريبلي_خيارات_ريسبونس` | `chat_xdk.QuickReplyOptionsResponse` | دالة |
| `تشات_كسدك_كويك_ريبلي_خيارات_ريكويست` | `chat_xdk.QuickReplyOptionsRequest` | دالة |
| `تشات_كسدك_كويك_ريبلي_ريسبونس` | `chat_xdk.QuickReplyResponse` | دالة |
| `تشات_كسدك_كويك_ريبلي_ريكويست` | `chat_xdk.QuickReplyRequest` | دالة |
| `تشات_كسدك_ميساج_يفينت_سيجناتور` | `chat_xdk.MessageEventSignature` | دالة |
| `تشات_كسدك_ميسينج_سيجنينج_مفتاح` | `chat_xdk.MissingSigningKey` | دالة |
| `تشات_كسدك_ونديكريبتابل_مفتاح_تشانج` | `chat_xdk.UndecryptableKeyChange` | دالة |
| `تشات_كسدك_ونفيريفيد_مفتاح_تشانج` | `chat_xdk.UnverifiedKeyChange` | دالة |
| `تشات_كسدك_ينفاليد_بين_خطأ` | `chat_xdk.InvalidPinError` | دالة |
| `تشات_كسدك_ينفاليد_حالة_خطأ` | `chat_xdk.InvalidStateError` | دالة |
| `تشات_كسدك_ينفاليد_ينبوت_خطأ` | `chat_xdk.InvalidInputError` | دالة |
