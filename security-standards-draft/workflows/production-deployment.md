# Production deployment / نشر در محیط اصلی

## English

Use this only when someone asks for a deployment. Approval of a fix is not approval to deploy.

The responsible project developer must approve a named release directly in the session. The request must state:

- the release or artifact, commit and environment;
- expected impact and any data migration;
- checks completed, failed or blocked, and open findings;
- active critical exceptions, with both confirmations checked by a person;
- the approved deployment procedure and who runs it;
- the rollback steps and how success is confirmed.

Ask for anything missing. Do not assume credentials, a provider or a procedure. Deployment that needs GitHub or stored credentials is run by a person or by the project's approved automation, not by the agent. Record the decision with `subject_type` set to `production_deployment`.

## دری

این روند تنها زمانی استفاده می‌شود که کسی نشر را درخواست کند. تأیید اصلاح به معنای تأیید نشر نیست.

توسعه‌دهندهٔ مسئول باید یک نسخهٔ مشخص را مستقیماً در گفتگو تأیید کند. درخواست باید موارد زیر را بیان کند:

- نسخه یا artifact، کامیت و محیط؛
- تأثیر مورد انتظار و هر انتقال معلومات؛
- آزمایش‌های موفق، ناموفق یا اجرا‌نشده و یافته‌های باز؛
- استثناهای حیاتی فعال که یک شخص هر دو تأیید آن‌ها را بررسی کرده باشد؛
- روند تأییدشدهٔ نشر و شخص اجراکننده؛
- مراحل بازگشت و روش تأیید موفقیت.

هر مورد نامعلوم را بپرسید. اعتبارنامه، ارائه‌دهنده یا روند را فرض نکنید. نشری که به GitHub یا اعتبارنامهٔ ذخیره‌شده نیاز دارد توسط یک شخص یا سیستم خودکار تأییدشدهٔ پروژه اجرا می‌شود، نه توسط ایجنت. تصمیم را با `subject_type` برابر `production_deployment` ثبت کنید.
