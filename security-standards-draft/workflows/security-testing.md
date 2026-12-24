# Security testing / آزمایش امنیتی

## English

- Test locally with synthetic accounts and data. Replace SMS, email, payment and AI providers with mocks.
- Ask before using staging, contacting an external system, installing a tool or spending money. Production security testing always needs separate approval.
- For High and Critical controls, run every positive (`P`) and negative (`N`) test listed in the standard, plus regression tests. Call the server directly as well as through the interface. Use the [test patterns](../guides/test-patterns.md) for permissions and AI features.
- Control time in tests where possible, instead of waiting for real cooldowns.
- Record the test ID, command, result and evidence. Use `pass`, `fail` or `blocked`.
- If a required test cannot run, mark it `blocked`, say why and ask how to proceed. The finding cannot be `verified`.
- Never change a test only to make it pass.

## دری

- آزمایش را محلی و با حساب‌ها و معلومات ساختگی انجام دهید. برای پیامک، ایمیل، پرداخت و هوش مصنوعی از mock استفاده کنید.
- پیش از استفاده از staging، تماس با سیستم بیرونی، نصب ابزار یا مصرف پول بپرسید. آزمایش امنیتی در محیط اصلی همیشه تأیید جداگانه می‌خواهد.
- برای کنترول‌های زیاد (High) و حیاتی (Critical)، همهٔ آزمایش‌های مثبت (`P`) و منفی (`N`) معیار و آزمایش‌های رگرسیون را اجرا کنید. سرور را هم مستقیم و هم از طریق رابط کاربری آزمایش کنید. برای صلاحیت‌ها و هوش مصنوعی از [الگوهای آزمایش](../guides/test-patterns.md) استفاده کنید.
- تا حد امکان زمان را در آزمایش کنترول کنید و منتظر گذشت زمان واقعی نمانید.
- شناسهٔ آزمایش، دستور، نتیجه و شواهد را ثبت کنید. از `pass`، `fail` یا `blocked` استفاده کنید.
- اگر آزمایش لازم اجرا نمی‌شود، آن را `blocked` ثبت کنید، دلیل را بنویسید و راه ادامه را بپرسید. یافته نمی‌تواند `verified` شود.
- هرگز آزمایش را تنها برای موفق‌شدن آن تغییر ندهید.
