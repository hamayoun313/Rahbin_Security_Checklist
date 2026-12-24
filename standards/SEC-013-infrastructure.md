# SEC-013 — Server & Cloud Infrastructure Security / امنیت سرور و زیرساخت ابری

**Version / نسخه:** 0.9.2-draft · **Status / وضعیت:** approved, baselines approved / تأییدشده، سطوح پایه تأییدشده

## Overview / معرفی

### English

**Purpose.** Keep servers, cloud services and containers closed by default, up to date and controlled only by approved people.

**Applies to** any project that runs on a server, cloud account, container platform or hosting service. Mark a control `not_applicable`, with evidence, when the project has no such function. When a provider manages a part, record what the provider covers and what remains with the project.

**Rules for every control**

- An audit reads the project's local files and evidence supplied by the developer. It does not sign in to a server or cloud account.
- Never scan ports, contact outside infrastructure or change a live setting without separate approval. If only the live system can prove a point, record `unable_to_verify`.
- Use the provider's current official guidance for exact settings, and record its date.
- Database exposure belongs to [SEC-006](SEC-006-database.md), secrets to [SEC-009](SEC-009-secrets.md) and pipelines to [SEC-015](SEC-015-github-cicd.md).

**Exceptions.** Turning off a protection whose baseline is Critical needs the [two-person exception](../workflows/finding-approval.md).

**Reporting.** Follow [Security audit](../workflows/security-audit.md) and [Severity scoring](../guides/severity-scoring.md). Sources are in the [source map](../references/source-map.md).

### دری

**هدف.** سرور، خدمت ابری و container به‌طور پیش‌فرض بسته، به‌روز و تنها در کنترول اشخاص تأییدشده باشد.

**کاربرد** برای هر پروژه‌ای که در سرور، حساب ابری، پلتفرم container یا خدمت میزبانی اجرا می‌شود. اگر پروژه چنین وظیفه‌ای ندارد، کنترول را با شواهد `not_applicable` ثبت کنید. اگر ارائه‌دهنده بخشی را مدیریت می‌کند، سهم ارائه‌دهنده و سهم پروژه را ثبت کنید.

**قوانین برای همهٔ کنترول‌ها**

- بررسی، فایل محلی پروژه و شواهد توسعه‌دهنده را می‌خواند و وارد سرور یا حساب ابری نمی‌شود.
- بدون تأیید جداگانه هرگز پورت را اسکن نکنید، با زیرساخت بیرونی تماس نگیرید و تنظیم زنده را تغییر ندهید. اگر تنها سیستم زنده موضوعی را ثابت کرده می‌تواند، `unable_to_verify` ثبت کنید.
- برای تنظیمات دقیق از رهنمود رسمی فعلی ارائه‌دهنده استفاده و تاریخ آن را ثبت کنید.
- دسترسی پایگاه داده مربوط به [SEC-006](SEC-006-database.md)، اسرار مربوط به [SEC-009](SEC-009-secrets.md) و pipeline مربوط به [SEC-015](SEC-015-github-cicd.md) است.

**استثناها.** غیرفعال‌کردن محافظتی که سطح پایهٔ آن Critical است به [استثنای دو نفره](../workflows/finding-approval.md) نیاز دارد.

**گزارش.** [بررسی امنیتی](../workflows/security-audit.md) و [نمره‌دهی شدت خطر](../guides/severity-scoring.md) را رعایت کنید. منابع در [نقشهٔ منابع](../references/source-map.md) هستند.

## Controls / کنترول‌ها

### SEC-013-001 — Server and cloud asset inventory / فهرست سرورها و منابع ابری

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — a forgotten server receives no updates or checks. / سرور فراموش‌شده به‌روزرسانی و بررسی دریافت نمی‌کند.

#### English

- **Requirement:** The project must keep a current list of its servers, cloud services, containers, domains and public addresses, with owner, environment, purpose and exposure.
- **Applies when:** The project has any hosted part.
- **Audit:** Compare infrastructure files, deployment settings, domain records in the project and the supplied asset list. Report items without an owner, purpose or environment, and test systems with no end date.
- **Project settings:** Where the list is kept, owner, review interval, and steps for removing an item, including its domain record.

#### دری

- **نیازمندی:** پروژه باید فهرست به‌روز سرور، خدمت ابری، container، دامنه و آدرس عمومی خود را با مالک، محیط، هدف و میزان دسترسی عمومی نگه دارد.
- **زمان کاربرد:** زمانی که پروژه بخش میزبانی‌شده دارد.
- **بررسی:** فایل زیرساخت، تنظیمات استقرار، ثبت دامنهٔ موجود در پروژه و فهرست داده‌شده را مقایسه کنید. مورد بدون مالک، هدف یا محیط و سیستم آزمایشی بدون تاریخ پایان را گزارش دهید.
- **تنظیمات پروژه:** محل فهرست، مالک، فاصلهٔ مرور، و مراحل حذف یک مورد، به‌شمول ثبت دامنهٔ آن.

### SEC-013-002 — Network exposure and firewall rules / دسترسی شبکه و قوانین firewall

**Baseline / سطح پایه:** High (approved / تأییدشده) — each open port gives an attacker another place to try. / هر پورت باز محل دیگری برای تلاش مهاجم است.

#### English

- **Requirement:** Every network must refuse connections by default. Only approved services, sources and ports may be open, and outgoing access from sensitive systems must also be limited.
- **Applies when:** The project controls a network rule, firewall, load balancer or published port.
- **Audit:** Read the rules in infrastructure files, containers and host settings, including IPv6. Look for sources open to everyone, wide port ranges, management pages and rules without a reason. Do not probe the live addresses.
- **Project settings:** Approved public services, sources, ports, outgoing destinations, and rule owner.
- **Implementation:** Put only the public entry point on the internet and keep the application and data on private networks. Write each rule with its purpose and narrowest source. Separate public, internal and administration traffic. Prevent traffic from going around the approved proxy. Give temporary rules an end date, and check the files automatically.
- **Tests:**
  - `P1` Approved traffic passes in the local or test configuration.
  - `N1` A rule that opens an unapproved port or source to everyone fails the check.
  - `N2` A public service cannot reach an unapproved internal service in the test network.
  - `N3` IPv6 and published container ports follow the same limits.

#### دری

- **نیازمندی:** هر شبکه باید اتصال را به‌طور پیش‌فرض رد کند. تنها خدمت، منبع و پورت تأییدشده باز باشد و دسترسی خروجی سیستم حساس هم محدود شود.
- **زمان کاربرد:** زمانی که پروژه قانون شبکه، firewall، load balancer یا پورت نشرشده را کنترول می‌کند.
- **بررسی:** قوانین فایل زیرساخت، container و host را بخوانید، به‌شمول IPv6. منبع باز برای همه، محدودهٔ وسیع پورت، صفحهٔ مدیریت و قانون بدون دلیل را جستجو کنید. آدرس زنده را آزمایش نکنید.
- **تنظیمات پروژه:** خدمت عمومی، منبع، پورت و مقصد خروجی تأییدشده، و مالک قانون.
- **تطبیق:** تنها محل ورود عمومی را در انترنت بگذارید و برنامه و معلومات را در شبکهٔ خصوصی نگه دارید. هر قانون را با هدف و محدودترین منبع بنویسید. ترافیک عمومی، داخلی و مدیریت را جدا کنید. نگذارید ترافیک از کنار پراکسی تأییدشده بگذرد. به قانون موقت تاریخ پایان بدهید و فایل‌ها را خودکار بررسی کنید.
- **آزمایش‌ها:**
  - `P1` ترافیک تأییدشده در تنظیمات محلی یا آزمایشی می‌گذرد.
  - `N1` قانونی که پورت یا منبع تأییدنشده را برای همه باز می‌کند در بررسی ناکام می‌شود.
  - `N2` خدمت عمومی در شبکهٔ آزمایشی به خدمت داخلی تأییدنشده نمی‌رسد.
  - `N3` IPv6 و پورت نشرشدهٔ container همان محدودیت را دارند.

### SEC-013-003 — Secure administrator access / دسترسی امن مدیر

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — admin access controls every hosted system. / دسترسی مدیر همهٔ سیستم‌ها را کنترول می‌کند.

#### English

- **Requirement:** Access to manage servers and cloud accounts must be personal, protected with MFA, limited to approved paths and recorded. Shared accounts and direct password sign-in are not allowed.
- **Applies when:** People or tools can manage a server, cluster, hosting service or cloud account.
- **Audit:** Review supplied access lists and settings. Look for shared or default accounts, old users, permanent high access, administration open to the internet and the main cloud account used for daily work. Do not sign in to check.
- **Project settings:** Approved administrators, access path, session time, emergency access and owner, and review interval.
- **Implementation:** Use one identity for each person through the company's sign-in where possible. Require strong MFA. Give high access only for the approved task and time. Turn off remote password sign-in for servers, and limit management to a protected path. Keep the main cloud account for emergencies, protect its recovery details and alert on its use. Remove access as soon as a person leaves.
- **Tests:**
  - `P1` An approved test administrator enters through the approved path, and the event is recorded.
  - `N1` Sign-in without MFA, with a shared account or from an unapproved path is refused.
  - `N2` An ordinary test account cannot perform an administrative action.
  - `N3` Access ends at its approved time and after the person is removed.
  - `N4` A configuration that allows direct password or main-account remote access fails the check.

#### دری

- **نیازمندی:** دسترسی مدیریت سرور و حساب ابری باید شخصی، محافظت‌شده با MFA، محدود به مسیر تأییدشده و ثبت‌شده باشد. حساب مشترک و ورود مستقیم با رمز مجاز نیست.
- **زمان کاربرد:** زمانی که شخص یا ابزار سرور، cluster، خدمت میزبانی یا حساب ابری را مدیریت کرده می‌تواند.
- **بررسی:** فهرست دسترسی و تنظیمات داده‌شده را مرور کنید. حساب مشترک یا پیش‌فرض، کاربر قدیمی، صلاحیت بالای دایمی، مدیریت باز در انترنت و استفادهٔ روزمره از حساب اصلی ابری را جستجو کنید. برای بررسی وارد سیستم نشوید.
- **تنظیمات پروژه:** مدیران تأییدشده، مسیر دسترسی، مدت نشست، دسترسی اضطراری و مالک آن، و فاصلهٔ مرور.
- **تطبیق:** در صورت امکان از طریق ورود شرکت به هر شخص یک هویت بدهید. MFA قوی بخواهید. صلاحیت بالا را تنها برای کار و زمان تأییدشده بدهید. ورود راه دور سرور با رمز را خاموش و مدیریت را به مسیر محافظت‌شده محدود کنید. حساب اصلی ابری را برای حالت اضطراری نگه دارید، معلومات بازیابی آن را محافظت و هنگام استفاده هشدار بدهید. با خروج شخص فوراً دسترسی را بگیرید.
- **آزمایش‌ها:**
  - `P1` مدیر آزمایشی تأییدشده از مسیر تأییدشده وارد و رویداد ثبت می‌شود.
  - `N1` ورود بدون MFA، با حساب مشترک یا از مسیر تأییدنشده رد می‌شود.
  - `N2` حساب آزمایشی عادی عمل مدیریتی انجام داده نمی‌تواند.
  - `N3` دسترسی در زمان تعیین‌شده و پس از حذف شخص پایان می‌یابد.
  - `N4` تنظیماتی که ورود مستقیم با رمز یا ورود راه دور حساب اصلی را اجازه می‌دهد در بررسی ناکام می‌شود.

### SEC-013-004 — Least-privilege cloud permissions / صلاحیت ابری با کمترین دسترسی

**Baseline / سطح پایه:** High (approved / تأییدشده) — one wide permission can open many cloud services. / یک صلاحیت وسیع می‌تواند خدمات ابری زیادی را باز کند.

#### English

- **Requirement:** Every person, service and tool in the cloud must have only the actions and resources it needs. Permissions that can create or increase other permissions need separate approval.
- **Applies when:** The project uses cloud or cluster permissions.
- **Audit:** Read roles and policies in the project. Look for "all actions" or "all resources", unused roles, long-lived keys, roles that outsiders can use and ways to gain a higher role through another service.
- **Project settings:** Role purpose, permitted actions and resources, who may use it, high-risk actions, and review interval.
- **Implementation:** Give workloads short-lived identity instead of stored keys. Separate deployment, running, reading and administration roles. Name the exact resources and trusted caller. Set an upper limit on what a role can pass to another. Review unused access and remove it after approval. Test policy changes locally or in an approved test account.
- **Tests:**
  - `P1` The service performs its approved cloud action.
  - `N1` An unlisted action or resource is refused by the policy test.
  - `N2` A normal role cannot create, take or pass a higher role.
  - `N3` An unapproved account, service or repository cannot use the role.

#### دری

- **نیازمندی:** هر شخص، خدمت و ابزار ابری باید تنها به عمل و منبع لازم دسترسی داشته باشد. صلاحیتی که صلاحیت دیگر را ساخته یا زیاد کرده می‌تواند به تأیید جداگانه نیاز دارد.
- **زمان کاربرد:** زمانی که پروژه صلاحیت ابری یا cluster دارد.
- **بررسی:** نقش و پالیسی پروژه را بخوانید. «همهٔ عملیات» یا «همهٔ منابع»، نقش بی‌استفاده، کلید طولانی‌مدت، نقش قابل استفادهٔ بیرونی و راه گرفتن نقش بالاتر از خدمت دیگر را جستجو کنید.
- **تنظیمات پروژه:** هدف نقش، عمل و منبع مجاز، استفاده‌کنندهٔ مجاز، عملیات پرخطر، و فاصلهٔ مرور.
- **تطبیق:** به workload به‌جای کلید ذخیره‌شده هویت کوتاه‌مدت بدهید. نقش استقرار، اجرا، خواندن و مدیریت را جدا کنید. منبع و فراخوان قابل اعتماد را دقیق نام ببرید. برای صلاحیتی که نقش به دیگری داده می‌تواند حد بالا بگذارید. دسترسی بی‌استفاده را مرور و پس از تأیید حذف کنید. تغییر پالیسی را محلی یا در حساب آزمایشی تأییدشده آزمایش کنید.
- **آزمایش‌ها:**
  - `P1` خدمت عمل ابری تأییدشدهٔ خود را انجام می‌دهد.
  - `N1` عمل یا منبع فهرست‌نشده در آزمایش پالیسی رد می‌شود.
  - `N2` نقش عادی نقش بالاتر را ساخته، گرفته یا داده نمی‌تواند.
  - `N3` حساب، خدمت یا مخزن تأییدنشده از نقش استفاده کرده نمی‌تواند.

### SEC-013-005 — Operating system and service hardening / سخت‌سازی سیستم‌عامل و خدمات

**Baseline / سطح پایه:** High (approved / تأییدشده) — default settings often include functions nobody needs. / تنظیمات پیش‌فرض اغلب قابلیت‌های غیرضروری دارد.

#### English

- **Requirement:** Servers and services must start from an approved secure setup with unneeded programs, accounts and functions removed. Services must run without administrator rights where possible.
- **Applies when:** The project controls an operating system, server image, web server or other service.
- **Audit:** Compare setup files with the approved setup and official guidance. Look for default accounts, sample pages, unneeded services, wide file permissions and applications running as administrator.
- **Project settings:** Approved images and setup, guidance used and date, services needed, and exceptions with a reason.
- **Implementation:** Create servers from versioned setup files instead of changing them by hand. Use small maintained images. Turn on only needed services and give each its own low-permission account. Protect settings and log files. Use the system's isolation features where they fit. Test the application after each hardening change.
- **Tests:**
  - `P1` The approved application starts and works with the secure setup.
  - `N1` A default account, unneeded service or administrator process fails the check.
  - `N2` The application's account cannot change its program or system files.
  - `N3` A server built again from the files has the same protected settings.

#### دری

- **نیازمندی:** سرور و خدمت باید از تنظیمات امن تأییدشده آغاز شود و برنامه، حساب و قابلیت غیرضروری آن حذف شده باشد. خدمت باید تا حد امکان بدون صلاحیت مدیر اجرا شود.
- **زمان کاربرد:** زمانی که پروژه سیستم‌عامل، تصویر سرور، سرور وب یا خدمت دیگر را کنترول می‌کند.
- **بررسی:** فایل تنظیم را با تنظیمات تأییدشده و رهنمود رسمی مقایسه کنید. حساب پیش‌فرض، صفحهٔ نمونه، خدمت غیرضروری، صلاحیت وسیع فایل و برنامهٔ اجراشده با صلاحیت مدیر را جستجو کنید.
- **تنظیمات پروژه:** تصویر و تنظیمات تأییدشده، رهنمود و تاریخ آن، خدمات لازم، و استثنا با دلیل.
- **تطبیق:** سرور را از فایل تنظیم نسخه‌دار بسازید، نه با تغییر دستی. تصویر کوچک نگهداری‌شده را استفاده کنید. تنها خدمت لازم را فعال و به هر کدام حساب کم‌صلاحیت بدهید. فایل تنظیمات و لاگ را محافظت کنید. قابلیت جداسازی سیستم را در صورت مناسب‌بودن استفاده کنید. پس از هر سخت‌سازی برنامه را آزمایش کنید.
- **آزمایش‌ها:**
  - `P1` برنامهٔ تأییدشده با تنظیمات امن آغاز می‌شود و کار می‌کند.
  - `N1` حساب پیش‌فرض، خدمت غیرضروری یا process مدیر در بررسی ناکام می‌شود.
  - `N2` حساب برنامه فایل برنامه یا سیستم را تغییر داده نمی‌تواند.
  - `N3` سرور دوباره‌ساخته‌شده از فایل‌ها همان تنظیمات محافظت‌شده را دارد.

### SEC-013-006 — Security patching / نصب اصلاحات امنیتی

**Baseline / سطح پایه:** High (approved / تأییدشده) — known weaknesses are often attacked soon after publication. / ضعف شناخته‌شده اغلب زود پس از نشر مورد حمله قرار می‌گیرد.

#### English

- **Requirement:** Security updates for systems, services and images must be found, judged, tested and installed within approved times. Unsupported software must have a removal date.
- **Applies when:** The project controls any system, platform version or base image.
- **Audit:** Compare versions with the supplied asset list and an approved vulnerability source. Record the source date. Look for images that have not been rebuilt, unsupported versions and updates waiting without an owner. Ask before any online query.
- **Project settings:** Update time for each severity, maintenance time, emergency process, owner, and exception end date.
- **Implementation:** Watch official notices for each listed product. Judge exposure and real use, not only the score. Test the update, prepare a way back and install it in stages. Rebuild and redeploy images instead of changing a running container. Confirm the running version afterwards. Installation in production needs its own approval.
- **Tests:**
  - `P1` An approved test update installs, and the application still works.
  - `N1` An unsupported or overdue version fails the check.
  - `N2` A failed test update returns to the approved working state.
  - `N3` An old image cannot pass the deployment check after its approved time.

#### دری

- **نیازمندی:** به‌روزرسانی امنیتی سیستم، خدمت و تصویر باید پیدا، ارزیابی، آزمایش و در زمان تأییدشده نصب شود. نرم‌افزار بدون پشتیبانی باید تاریخ حذف داشته باشد.
- **زمان کاربرد:** زمانی که پروژه سیستم، نسخهٔ پلتفرم یا تصویر پایه را کنترول می‌کند.
- **بررسی:** نسخه‌ها را با فهرست داده‌شده و منبع تأییدشدهٔ آسیب‌پذیری مقایسه و تاریخ منبع را ثبت کنید. تصویر دوباره‌ساخته‌نشده، نسخهٔ بدون پشتیبانی و به‌روزرسانی منتظر بدون مالک را جستجو کنید. پیش از جستجوی آنلاین بپرسید.
- **تنظیمات پروژه:** مهلت هر شدت، زمان نگهداری، روند اضطراری، مالک، و تاریخ پایان استثنا.
- **تطبیق:** اعلان رسمی هر محصول فهرست‌شده را دنبال کنید. در معرض بودن و استفادهٔ واقعی را ارزیابی کنید، نه تنها نمره را. به‌روزرسانی را آزمایش، راه بازگشت را آماده و مرحله‌ای نصب کنید. تصویر را دوباره بسازید و مستقر کنید، نه اینکه container در حال اجرا را تغییر دهید. سپس نسخهٔ فعال را تأیید کنید. نصب در محیط اصلی به تأیید جداگانه نیاز دارد.
- **آزمایش‌ها:**
  - `P1` به‌روزرسانی آزمایشی تأییدشده نصب می‌شود و برنامه کار می‌کند.
  - `N1` نسخهٔ بدون پشتیبانی یا گذشته از مهلت در بررسی ناکام می‌شود.
  - `N2` به‌روزرسانی آزمایشی ناکام به وضعیت سالم تأییدشده برمی‌گردد.
  - `N3` تصویر قدیمی پس از مهلت تأییدشده از بررسی استقرار نمی‌گذرد.

### SEC-013-007 — Container and workload isolation / جداسازی container و workload

**Baseline / سطح پایه:** High (approved / تأییدشده) — one attacked service should not reach the whole host. / خدمت مورد حمله نباید به تمام host برسد.

#### English

- **Requirement:** Containers and other workloads must run with the least system access, limited resources and separation from other services. They must not control the host or container platform unless approved.
- **Applies when:** The project uses containers, clusters, functions or several workloads on one host.
- **Audit:** Read container and cluster files. Look for administrator users, privileged mode, host folders or network, the container control socket, shared identities and missing limits. Check who can start a workload.
- **Project settings:** Approved exceptions, resource limits, allowed connections, and shared folders.
- **Implementation:** Run as an ordinary user with a read-only main file system and write access only where needed. Remove extra system powers. Mount no host folder or control socket by default. Set processor, memory and process limits. Give each workload its own identity, and allow only listed connections. Enforce these rules before a workload starts.
- **Tests:**
  - `P1` The application works with its approved limits.
  - `N1` Privileged mode, an administrator user, a host folder or a control socket fails the check.
  - `N2` One test workload cannot read another's files, secrets or private service.
  - `N3` A workload that reaches its resource limit does not stop the others.

#### دری

- **نیازمندی:** container و workload باید با کمترین دسترسی سیستم، منابع محدود و جدا از خدمات دیگر اجرا شود. بدون تأیید نباید host یا پلتفرم container را کنترول کند.
- **زمان کاربرد:** زمانی که پروژه container، cluster، function یا چند workload در یک host دارد.
- **بررسی:** فایل container و cluster را بخوانید. کاربر مدیر، حالت privileged، پوشه یا شبکهٔ host، socket کنترول container، هویت مشترک و نبود حد را جستجو کنید. ببینید چه کسی workload را آغاز کرده می‌تواند.
- **تنظیمات پروژه:** استثنای تأییدشده، حد منابع، اتصال مجاز، و پوشهٔ مشترک.
- **تطبیق:** با کاربر عادی، سیستم فایل اصلی تنها‌خواندنی و نوشتن در محل لازم اجرا کنید. صلاحیت اضافی سیستم را حذف کنید. پوشهٔ host یا socket کنترول را پیش‌فرض وصل نکنید. حد پردازنده، حافظه و process بگذارید. به هر workload هویت جدا بدهید و تنها اتصال فهرست‌شده را اجازه دهید. این قوانین را پیش از آغاز workload اجرا کنید.
- **آزمایش‌ها:**
  - `P1` برنامه با حدهای تأییدشده کار می‌کند.
  - `N1` حالت privileged، کاربر مدیر، پوشهٔ host یا socket کنترول در بررسی ناکام می‌شود.
  - `N2` یک workload آزمایشی فایل، راز یا خدمت خصوصی دیگری را خوانده نمی‌تواند.
  - `N3` workload رسیده به حد منابع، بقیه را متوقف نمی‌کند.

### SEC-013-008 — Separate environments / جداسازی محیط‌ها

**Baseline / سطح پایه:** High (approved / تأییدشده) — a mistake in testing should not affect customers. / اشتباه در آزمایش نباید بر مشتریان اثر کند.

#### English

- **Requirement:** Development, test and production must have separate identities, networks, data and secrets. No test system may change production.
- **Applies when:** The project has production and at least one other environment.
- **Audit:** Compare accounts, addresses, storage, roles and settings across environments. Look for shared databases, copied secrets, trust between networks and a default setting that points to production.
- **Project settings:** Environment list, separation method, people with access, approved connections, and data rules from SEC-006-009.
- **Implementation:** Prefer separate cloud accounts or an equally strong boundary. Use clear names and require an exact environment choice for every deployment. Stop when it is missing. Keep production credentials unavailable to test jobs. Protect test systems from the public and delete temporary ones on time.
- **Tests:**
  - `P1` A test deployment uses only test resources.
  - `N1` A test identity is refused every production action in the policy test, without contacting production.
  - `N2` A missing or unknown environment stops the operation.
  - `N3` A test configuration with a production address, database or secret reference fails the check.

#### دری

- **نیازمندی:** توسعه، آزمایش و محیط اصلی باید هویت، شبکه، معلومات و راز جدا داشته باشند. هیچ سیستم آزمایشی نباید محیط اصلی را تغییر داده بتواند.
- **زمان کاربرد:** زمانی که پروژه محیط اصلی و حداقل یک محیط دیگر دارد.
- **بررسی:** حساب، آدرس، ذخیره، نقش و تنظیمات محیط‌ها را مقایسه کنید. پایگاه دادهٔ مشترک، راز کاپی‌شده، اعتماد میان شبکه و تنظیم پیش‌فرض محیط اصلی را جستجو کنید.
- **تنظیمات پروژه:** فهرست محیط‌ها، روش جداسازی، اشخاص دارای دسترسی، اتصال تأییدشده، و قوانین معلومات از SEC-006-009.
- **تطبیق:** حساب ابری جدا یا مرز به همان اندازه قوی را ترجیح دهید. نام روشن بگذارید و برای هر استقرار انتخاب دقیق محیط بخواهید. در نبود آن متوقف شوید. اعتبارنامهٔ محیط اصلی را به کار آزمایشی ندهید. سیستم آزمایشی را از دسترسی عمومی محافظت و سیستم موقت را به‌موقع حذف کنید.
- **آزمایش‌ها:**
  - `P1` استقرار آزمایشی تنها از منابع آزمایشی استفاده می‌کند.
  - `N1` هویت آزمایشی در آزمایش پالیسی و بدون تماس با محیط اصلی برای هر عمل آن رد می‌شود.
  - `N2` محیط ناموجود یا ناشناخته عملیات را متوقف می‌کند.
  - `N3` تنظیمات آزمایشی دارای آدرس، پایگاه داده یا مرجع راز محیط اصلی در بررسی ناکام می‌شود.

### SEC-013-009 — No unintended public cloud storage / نبود ذخیرهٔ ابری عمومی ناخواسته

**Baseline / سطح پایه:** Critical (approved / تأییدشده) — public storage exposes files without any sign-in. / ذخیرهٔ عمومی فایل‌ها را بدون ورود افشا می‌کند.

#### English

- **Requirement:** Cloud storage, snapshots, disk images and container registries must be private by default. Public access needs a separate approved place, purpose and owner.
- **Applies when:** The project uses cloud storage, snapshots, images or a registry.
- **Audit:** Read access rules at account, storage and file level, including shared links and access from other accounts. Look for public listing, public writing and copies in other regions. Do not open a suspected public address.
- **Project settings:** Approved public items, owner, purpose, review date, and permitted outside accounts.
- **Implementation:** Turn on the provider's account-wide public access block where available. Store approved public files separately from private data. Grant access to named identities. Check every infrastructure change, and alert when access becomes public. If private data may already be public, follow the urgent finding process. A person makes the live change after approval.
- **Tests:**
  - `P1` An approved identity reads its private test file.
  - `N1` A signed-out identity cannot read, list or write private storage in the policy test.
  - `N2` A change that makes storage, a snapshot, image or registry public fails the check.
  - `N3` An unapproved outside account is refused.
  - `N4` An approved public area cannot contain an item marked private.

#### دری

- **نیازمندی:** ذخیرهٔ ابری، snapshot، تصویر دیسک و registry مربوط به container باید به‌طور پیش‌فرض خصوصی باشد. دسترسی عمومی به محل جدا، هدف و مالک تأییدشده نیاز دارد.
- **زمان کاربرد:** زمانی که پروژه ذخیرهٔ ابری، snapshot، تصویر یا registry دارد.
- **بررسی:** قوانین دسترسی حساب، محل ذخیره و فایل را بخوانید، به‌شمول لینک مشترک و دسترسی حساب دیگر. فهرست‌کردن یا نوشتن عمومی و کاپی منطقهٔ دیگر را جستجو کنید. آدرس عمومی احتمالی را باز نکنید.
- **تنظیمات پروژه:** موارد عمومی تأییدشده، مالک، هدف، تاریخ مرور، و حساب بیرونی مجاز.
- **تطبیق:** مسدودسازی دسترسی عمومی ارائه‌دهنده را در صورت امکان برای تمام حساب فعال کنید. فایل عمومی تأییدشده را جدا از معلومات خصوصی ذخیره کنید. به هویت مشخص دسترسی بدهید. هر تغییر زیرساخت را بررسی و هنگام عمومی‌شدن هشدار بدهید. اگر معلومات خصوصی احتمالاً عمومی شده، روند یافتهٔ عاجل را اجرا کنید. تغییر زنده را یک شخص پس از تأیید انجام می‌دهد.
- **آزمایش‌ها:**
  - `P1` هویت تأییدشده فایل آزمایشی خصوصی خود را می‌خواند.
  - `N1` هویت واردنشده در آزمایش پالیسی ذخیرهٔ خصوصی را خوانده، فهرست یا نوشته نمی‌تواند.
  - `N2` تغییری که ذخیره، snapshot، تصویر یا registry را عمومی می‌سازد در بررسی ناکام می‌شود.
  - `N3` حساب بیرونی تأییدنشده رد می‌شود.
  - `N4` محل عمومی تأییدشده موردی با علامت خصوصی داشته نمی‌تواند.

### SEC-013-010 — Change, drift and recovery records / ثبت تغییر، انحراف و بازیابی

**Baseline / سطح پایه:** Medium (approved / تأییدشده) — unrecorded changes are hard to find and undo. / تغییر ثبت‌نشده سخت پیدا و برگردانده می‌شود.

#### English

- **Requirement:** Infrastructure changes must be reviewed, recorded and possible to undo. The project must regularly compare the live setup with its approved files.
- **Applies when:** The project controls infrastructure.
- **Audit:** Check change records, approvals, the last supplied comparison and recovery steps. Look for manual changes, protected settings missing from the files and state files that contain secrets.
- **Project settings:** Who approves and applies changes, comparison interval, how urgent manual changes are recorded, and recovery owner. Backup rules are in [SEC-017](SEC-017-backup-recovery.md).

#### دری

- **نیازمندی:** تغییر زیرساخت باید مرور، ثبت و قابل بازگشت باشد. پروژه باید تنظیمات زنده را به‌طور منظم با فایل تأییدشده مقایسه کند.
- **زمان کاربرد:** زمانی که پروژه زیرساخت را کنترول می‌کند.
- **بررسی:** ثبت تغییر، تأیید، آخرین مقایسهٔ داده‌شده و مراحل بازیابی را ببینید. تغییر دستی، تنظیم محافظتی بیرون از فایل و فایل state دارای راز را جستجو کنید.
- **تنظیمات پروژه:** شخص تأییدکننده و اجراکننده، فاصلهٔ مقایسه، روش ثبت تغییر دستی عاجل، و مسئول بازیابی. قوانین نسخهٔ پشتیبان در [SEC-017](SEC-017-backup-recovery.md) است.
