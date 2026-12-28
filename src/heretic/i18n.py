# SPDX-License-Identifier: AGPL-3.0-or-later

from typing import Literal


Language = Literal["en", "ar"]


MESSAGES = {
    "en": {
        "config_errors": "Configuration contains {count} errors:",
        "help_hint": "Run [bold]heretic --help[/] or see [bold]config.default.toml[/] for details about configuration parameters.",
        "export_title": "How do you want to export the model?",
        "export_merge": "Merge the LoRA and export the full model",
        "export_merge_ram": "Merge the LoRA and export the full model (requires sufficient RAM)",
        "export_adapter": "Export the LoRA only (can be merged later)",
        "checkpoint_finished": "[green]You have already processed this model.[/] You can show the results from the previous run, allowing you to export models or to run additional trials. Alternatively, you can ignore the previous run and start from scratch. This will delete the checkpoint file and all results from the previous run.",
        "checkpoint_interrupted": "[yellow]You have already processed this model, but the run was interrupted.[/] You can continue the previous run from where it stopped. This will override any specified settings. Alternatively, you can ignore the previous run and start from scratch. This will delete the checkpoint file and all results from the previous run.",
        "checkpoint_continue_results": "Show the results from the previous run",
        "checkpoint_continue": "Continue the previous run",
        "checkpoint_restart": "Ignore the previous run and start from scratch",
        "checkpoint_exit": "Exit program",
        "checkpoint_prompt": "How would you like to proceed?",
        "optimization_finished": "Optimization finished!",
        "loading_modifiers": "Loading and initializing modifiers...",
        "elapsed": "Elapsed time",
        "saving_adapter": "Saving LoRA adapter...",
        "saving_model": "Saving merged model...",
        "model_saved": "Model saved to [bold]{path}[/].",
        "uploading_adapter": "Uploading LoRA adapter...",
        "uploading_model": "Uploading merged model...",
        "model_uploaded": "Model uploaded to [bold]{repo}[/].",
        "chat_user": "User:",
        "chat_assistant": "Assistant:",
    },
    "ar": {
        "config_errors": "يتضمن إعداد Heretic {count} أخطاء:",
        "help_hint": "شغّل [bold]heretic --help[/] أو راجع [bold]config.default.toml[/] للاطلاع على خيارات الإعداد.",
        "export_title": "كيف تريد تصدير النموذج؟",
        "export_merge": "دمج مصفوفة LoRA وتصدير النموذج الكامل",
        "export_merge_ram": "دمج مصفوفة LoRA وتصدير النموذج الكامل (يتطلب ذاكرة وصول عشوائي كافية)",
        "export_adapter": "تصدير مصفوفة LoRA فقط (يمكن دمجها لاحقًا)",
        "checkpoint_finished": "[green]سبق أن عالجتَ هذا النموذج.[/] يمكنك عرض نتائج التشغيل السابق لتصدير النماذج أو تشغيل محاولات إضافية. وبديلًا من ذلك، يمكنك تجاهل التشغيل السابق والبدء من جديد، وهو ما يحذف ملف التقدم وجميع نتائجه.",
        "checkpoint_interrupted": "[yellow]سبق أن عالجتَ هذا النموذج، لكن التشغيل توقف قبل اكتماله.[/] يمكنك المتابعة من نقطة التوقف؛ وسيؤدي ذلك إلى تجاوز الإعدادات المحددة. وبديلًا من ذلك، يمكنك تجاهل التشغيل السابق والبدء من جديد، وهو ما يحذف ملف التقدم وجميع نتائجه.",
        "checkpoint_continue_results": "عرض نتائج التشغيل السابق",
        "checkpoint_continue": "متابعة التشغيل السابق",
        "checkpoint_restart": "تجاهل التشغيل السابق والبدء من جديد",
        "checkpoint_exit": "الخروج من البرنامج",
        "checkpoint_prompt": "كيف تريد المتابعة؟",
        "optimization_finished": "اكتمل التحسين!",
        "loading_modifiers": "جارٍ تحميل المعدلات وتهيئتها...",
        "elapsed": "الزمن المستغرق",
        "saving_adapter": "جارٍ حفظ مصفوفة LoRA...",
        "saving_model": "جارٍ حفظ النموذج المدموج...",
        "model_saved": "حُفظ النموذج في [bold]{path}[/].",
        "uploading_adapter": "جارٍ رفع مصفوفة LoRA...",
        "uploading_model": "جارٍ رفع النموذج المدموج...",
        "model_uploaded": "رُفع النموذج إلى [bold]{repo}[/].",
        "chat_user": "المستخدم:",
        "chat_assistant": "المساعد:",
    },
}


def message(language: Language, key: str, **values: object) -> str:
    template = MESSAGES.get(language, MESSAGES["en"]).get(key)
    if template is None:
        template = MESSAGES["en"][key]
    return template.format(**values)
