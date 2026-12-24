# Review and report / مرور و گزارش

## English

1. Update the JSON report from the [template](../templates/security-report.json). It is the single source for both report formats.
2. Validate the records, then create the Markdown report:

```bash
python3 tools/render_report.py REPORT.json REPORT.md
```

3. Store both files where the project decided. If no location is set, ask.
4. Check that no secret, code, token or unnecessary personal data is included.
5. State clearly what was not checked, which tests were blocked and what risk remains.
6. Hand over to a person. That person compares the code changes and approval records with their own knowledge of the approvals, preferably someone other than the approving developer. They then commit and push.

A complete report means the listed controls were assessed. It does not mean the project is secure or certified.

## دری

1. گزارش JSON را از روی [قالب](../templates/security-report.json) به‌روز کنید. این فایل منبع واحد هر دو شکل گزارش است.
2. ثبت‌ها را بررسی کنید و سپس با دستور بالا گزارش Markdown را بسازید.
3. هر دو فایل را در محل تعیین‌شدهٔ پروژه ذخیره کنید. اگر محلی تعیین نشده، بپرسید.
4. مطمئن شوید که هیچ راز، کد، توکن یا معلومات شخصی غیرضروری در گزارش نیست.
5. روشن بنویسید چه چیزی بررسی نشده، کدام آزمایش‌ها اجرا نشده و چه خطری باقی مانده است.
6. کار را به یک شخص بسپارید. او تغییرات کد و ثبت‌های تأیید را با آنچه از تأییدها می‌داند مقایسه می‌کند؛ بهتر است این شخص غیر از توسعه‌دهندهٔ تأییدکننده باشد. سپس او کامیت و push می‌کند.

گزارش کامل به این معناست که کنترول‌های فهرست‌شده ارزیابی شده‌اند، نه اینکه پروژه امن یا دارای تصدیق‌نامه است.
