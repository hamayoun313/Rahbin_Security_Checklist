# Security report / گزارش امنیتی: example-report-1

**Synthetic example, not a real project. / نمونهٔ ساختگی است، نه پروژهٔ واقعی.**

This report covers only the controls listed below. It is not a certification. / این گزارش تنها کنترول‌های زیر را پوشش می‌دهد و تصدیق‌نامه نیست.

| Field / مورد | Value / مقدار |
|---|---|
| Project / پروژه | example-shop |
| Framework version / نسخهٔ چارچوب | 0.9.6-draft |
| Audit status / وضعیت بررسی | complete / تکمیل |
| Trigger / دلیل آغاز | entry_prompt (Dev Example) |
| Branch and commit / برنچ و کامیت | develop @ example-commit |
| Uncommitted changes / تغییرات ثبت‌نشده | no / نخیر |
| Scope / محدوده | src/; tests/ |
| Excluded / استثنا | vendor/ |
| Stack / تکنالوژی | example web framework; example database |
| Started / آغاز | 2026-01-06T08:00:00Z |
| Completed / پایان | 2026-01-06T12:00:00Z |

## Not covered / پوشش داده نشده

- Online repository settings and pipeline files were not checked.
- Backup jobs, log storage and user data requests were not checked.

## Controls / کنترول‌ها

| Control / کنترول | Status / وضعیت | Reason or evidence / دلیل یا شواهد |
|---|---|---|
| SEC-001-001 | compliant / مطابق | src/login: limiter runs before password check; local tests P1, P2, N1 to N4 passed |
| SEC-001-002 | not_applicable / مرتبط نیست | Codes come from an authenticator app; nothing is sent. |
| SEC-001-003 | compliant / مطابق | FND-0001 fixed; required tests passed |
| SEC-001-004 | unable_to_verify / قابل تأیید نیست | The recovery service code is outside the authorized scope. |
| SEC-001-005 | compliant / مطابق | src/account: each flow has its own limit |
| SEC-001-006 | compliant / مطابق | src/api: all listed routes use the limiter |
| SEC-001-007 | compliant / مطابق | src/api: size, page and time limits tested |
| SEC-001-008 | not_applicable / مرتبط نیست | No paid provider is called. |
| SEC-001-009 | noncompliant / نامطابق | src/coupon: no limiter call; LIM-0003 is pending |
| SEC-001-010 | compliant / مطابق | src/limits: atomic counter with expiry |
| SEC-001-011 | compliant / مطابق | src/web: retry time comes from the server |
| SEC-001-012 | compliant / مطابق | src/limits: store failure tested for each operation |
| SEC-002-001 | compliant / مطابق | src/password: one rule on every path; local tests P1, P2, N1 to N3 passed |
| SEC-002-002 | compliant / مطابق | src/password: Argon2id with recorded parameters |
| SEC-002-003 | compliant / مطابق | src/login: separate state while MFA is pending |
| SEC-002-004 | compliant / مطابق | src/admin: MFA checked on every admin route |
| SEC-002-005 | compliant / مطابق | example decision: user MFA is optional and enforced once enabled |
| SEC-002-006 | compliant / مطابق | src/otp: code tied to account and purpose |
| SEC-002-007 | unable_to_verify / قابل تأیید نیست | The recovery service code is outside the authorized scope. |
| SEC-002-008 | compliant / مطابق | src/account: recent proof checked in each action |
| SEC-002-009 | compliant / مطابق | src/mfa: method active only after confirmation |
| SEC-002-010 | not_applicable / مرتبط نیست | No identity provider, social login or passkey is used. |
| SEC-002-011 | compliant / مطابق | src/login: same response for existing and missing accounts |
| SEC-002-012 | compliant / مطابق | src/events: synthetic compromise procedure tested |
| SEC-003-001 | compliant / مطابق | src/permissions: rules match the approved example matrix; unmarked routes fail a test |
| SEC-003-002 | compliant / مطابق | src/permissions: check runs before every protected action; access test passed |
| SEC-003-003 | compliant / مطابق | src/orders: lookup includes the user; access test passed for all actions |
| SEC-003-004 | compliant / مطابق | src/api: named fields for input and output |
| SEC-003-005 | not_applicable / مرتبط نیست | The example shop serves one company only. |
| SEC-003-006 | compliant / مطابق | src/admin: separate permission for each function |
| SEC-003-007 | compliant / مطابق | src/admin: role change limits and active-session refresh tested |
| SEC-003-008 | compliant / مطابق | src/jobs: each job has its own identity and permissions |
| SEC-003-009 | compliant / مطابق | src/events: role changes recorded; example access review dated 2026-01-02 |
| SEC-004-001 | compliant / مطابق | src/session: maintained library; random server-side session ID |
| SEC-004-002 | compliant / مطابق | src/session: each request checked against the session store; changed values refused |
| SEC-004-003 | compliant / مطابق | src/session: approved example idle and maximum age enforced on the server |
| SEC-004-004 | compliant / مطابق | src/login: new session after password and MFA; old value refused |
| SEC-004-005 | unable_to_verify / قابل تأیید نیست | Sign-out was tested, but ending sessions after recovery depends on the recovery service, which is outside the authorized scope. |
| SEC-004-006 | not_applicable / مرتبط نیست | Server-side sessions only; no refresh or long-lived token is used. |
| SEC-004-007 | compliant / مطابق | src/web: Secure, HttpOnly and SameSite cookie; cross-site test refused |
| SEC-004-008 | compliant / مطابق | src/account: device list and ending one session tested |
| SEC-004-009 | not_applicable / مرتبط نیست | Session IDs are random and stored on the server; no session, cookie or link is signed or encrypted. |
| SEC-004-010 | compliant / مطابق | src/events: session events recorded without session values |
| SEC-005-001 | compliant / مطابق | example API list matches the routes in src/api |
| SEC-005-002 | compliant / مطابق | src/api: authentication by default; route list test passed |
| SEC-005-003 | compliant / مطابق | src/api: request structure checked before business code |
| SEC-005-004 | compliant / مطابق | src/api: raw responses compared with the approved field list |
| SEC-005-005 | compliant / مطابق | src/api: local error tests showed no internal details |
| SEC-005-006 | compliant / مطابق | src/api: page and filter limits tested |
| SEC-005-007 | not_applicable / مرتبط نیست | The server makes no outgoing request to an address that outside input can affect. |
| SEC-005-008 | not_applicable / مرتبط نیست | No webhook is sent or received. |
| SEC-005-009 | compliant / مطابق | src/orders: repeated order request creates one order |
| SEC-005-010 | compliant / مطابق | src/api: one version; no debug route with production settings |
| SEC-005-011 | not_applicable / مرتبط نیست | No outside API is used. |
| SEC-006-001 | compliant / مطابق | src/db: separate accounts for the application, structure changes and reports; permission tests passed |
| SEC-006-002 | compliant / مطابق | src/db: private network settings; open-address check passed |
| SEC-006-003 | compliant / مطابق | src/db: encryption required and server name verified |
| SEC-006-004 | compliant / مطابق | src/db: credential comes from the example secret store; replacement tested with test values |
| SEC-006-005 | compliant / مطابق | src/db: shared layer requires the user; access test passed |
| SEC-006-006 | compliant / مطابق | src/reports: parameters and a fixed column list; access test passed |
| SEC-006-007 | compliant / مطابق | src/db/changes: reviewed files with a tested way back |
| SEC-006-008 | unable_to_verify / قابل تأیید نیست | Administrator access is managed outside the authorized scope. |
| SEC-006-009 | compliant / مطابق | tests/: synthetic data only |
| SEC-006-010 | compliant / مطابق | src/reports: export permission, expiry and formula tests passed |
| SEC-007-001 | compliant / مطابق | src/api: server checks on every listed input in scope |
| SEC-007-002 | compliant / مطابق | src/api: one shared text form before checking |
| SEC-007-003 | compliant / مطابق | src/db: parameters only; harmless quote test passed |
| SEC-007-004 | compliant / مطابق | src/: no command, evaluation or dynamic loading found |
| SEC-007-005 | compliant / مطابق | src/web: automatic encoding on; harmless marker shown as text |
| SEC-007-006 | not_applicable / مرتبط نیست | No file is opened from an outside name, ID or path. |
| SEC-007-007 | compliant / مطابق | src/api: JSON only, checked against a structure |
| SEC-007-008 | compliant / مطابق | src/orders: totals and stock worked out on the server; concurrent test passed |
| SEC-007-009 | compliant / مطابق | src/api: broken input refused without data change |
| SEC-008-001 | not_applicable / مرتبط نیست | The project does not receive, store or serve user files. |
| SEC-008-002 | not_applicable / مرتبط نیست | The project does not receive, store or serve user files. |
| SEC-008-003 | not_applicable / مرتبط نیست | The project does not receive, store or serve user files. |
| SEC-008-004 | not_applicable / مرتبط نیست | The project does not receive, store or serve user files. |
| SEC-008-005 | not_applicable / مرتبط نیست | The project does not receive, store or serve user files. |
| SEC-008-006 | not_applicable / مرتبط نیست | The project does not receive, store or serve user files. |
| SEC-008-007 | not_applicable / مرتبط نیست | The project does not receive, store or serve user files. |
| SEC-008-008 | not_applicable / مرتبط نیست | The project does not receive, store or serve user files. |
| SEC-008-009 | not_applicable / مرتبط نیست | The project does not receive, store or serve user files. |
| SEC-008-010 | not_applicable / مرتبط نیست | The project does not receive, store or serve user files. |
| SEC-009-001 | compliant / مطابق | example secret list matches the settings names |
| SEC-009-002 | compliant / مطابق | local file and history search found no secret; made-up secret was detected |
| SEC-009-003 | compliant / مطابق | src/config: start stops when a required secret is missing |
| SEC-009-004 | compliant / مطابق | example secret permissions differ for each service and environment |
| SEC-009-005 | compliant / مطابق | src/web: built client contains no server marker |
| SEC-009-006 | compliant / مطابق | src/events: made-up secret missing from every output |
| SEC-009-007 | compliant / مطابق | example offline check stopped a made-up secret |
| SEC-009-008 | compliant / مطابق | replacement practiced with test secrets; old value refused |
| SEC-009-009 | compliant / مطابق | example exposure practice completed with a made-up secret |
| SEC-010-001 | compliant / مطابق | example data list matches the fields in src/ |
| SEC-010-002 | compliant / مطابق | src/config: current TLS versions only; open API request refused |
| SEC-010-003 | compliant / مطابق | src/config: verification on; wrong-name test refused |
| SEC-010-004 | compliant / مطابق | src/mfa: authenticator secrets encrypted before storage; synthetic read test passed |
| SEC-010-005 | compliant / مطابق | src/mfa: maintained library with authenticated encryption; changed data refused |
| SEC-010-006 | unable_to_verify / قابل تأیید نیست | Values made by the recovery service are outside the authorized scope; the others use the secure source. |
| SEC-010-007 | compliant / مطابق | example key service: permissions tested with a test key |
| SEC-010-008 | compliant / مطابق | replacement and recovery practiced with a test key |
| SEC-010-009 | not_applicable / مرتبط نیست | No important data returns through a client, partner, queue or outside storage. |
| SEC-010-010 | not_applicable / مرتبط نیست | The project makes no statement about encryption. |
| SEC-011-001 | compliant / مطابق | src/web: text functions only; harmless marker shown as text on every page |
| SEC-011-002 | not_applicable / مرتبط نیست | No HTML or other rich content is accepted from outside. |
| SEC-011-003 | compliant / مطابق | src/web: session-tied token; request from another local origin refused |
| SEC-011-004 | compliant / مطابق | src/api: exact origin list; unlisted origin test refused |
| SEC-011-005 | compliant / مطابق | src/web: enforced policy lists only the project's own sources |
| SEC-011-006 | compliant / مطابق | src/web: headers present on pages, files and errors; framing test refused |
| SEC-011-007 | compliant / مطابق | src/login: destination chosen from a fixed list |
| SEC-011-008 | not_applicable / مرتبط نیست | No page loads a file from another company. |
| SEC-011-009 | compliant / مطابق | src/web: private responses not stored; two-user cache test passed |
| SEC-011-010 | compliant / مطابق | src/config: local production build refuses debug mode and sample accounts |
| SEC-012-001 | not_applicable / مرتبط نیست | The project has no mobile app. |
| SEC-012-002 | not_applicable / مرتبط نیست | The project has no mobile app. |
| SEC-012-003 | not_applicable / مرتبط نیست | The project has no mobile app. |
| SEC-012-004 | not_applicable / مرتبط نیست | The project has no mobile app. |
| SEC-012-005 | not_applicable / مرتبط نیست | The project has no mobile app. |
| SEC-012-006 | not_applicable / مرتبط نیست | The project has no mobile app. |
| SEC-012-007 | not_applicable / مرتبط نیست | The project has no mobile app. |
| SEC-012-008 | not_applicable / مرتبط نیست | The project has no mobile app. |
| SEC-012-009 | not_applicable / مرتبط نیست | The project has no mobile app. |
| SEC-012-010 | not_applicable / مرتبط نیست | The project has no mobile app. |
| SEC-013-001 | compliant / مطابق | example asset list matches the settings in src/config |
| SEC-013-002 | compliant / مطابق | src/config: only the web entry point is public; open-port test refused |
| SEC-013-003 | unable_to_verify / قابل تأیید نیست | Administrator access is managed outside the authorized scope. |
| SEC-013-004 | compliant / مطابق | src/config: named actions and resources; policy tests passed |
| SEC-013-005 | compliant / مطابق | src/config: ordinary user and approved minimal image |
| SEC-013-006 | unable_to_verify / قابل تأیید نیست | The running versions were not supplied. |
| SEC-013-007 | compliant / مطابق | src/config: resource limits set; privileged test configuration refused |
| SEC-013-008 | compliant / مطابق | src/config: separate references for each environment; unknown environment refused |
| SEC-013-009 | not_applicable / مرتبط نیست | No cloud storage, snapshot or registry is used. |
| SEC-013-010 | compliant / مطابق | example change records match the reviewed files |
| SEC-014-001 | compliant / مطابق | src/: lockfile matches the package file and imports |
| SEC-014-002 | compliant / مطابق | src/: one approved package source; unlisted test source refused |
| SEC-014-003 | compliant / مطابق | src/: strict installation; changed test package refused |
| SEC-014-004 | compliant / مطابق | example local source dated 2026-01-05; no open result |
| SEC-014-005 | compliant / مطابق | example update record includes tests and a way back |
| SEC-014-006 | compliant / مطابق | src/: every direct package has a confirmed use |
| SEC-014-007 | compliant / مطابق | src/: package scripts off; marker script did not run |
| SEC-014-008 | compliant / مطابق | example component record matches the local build |
| SEC-014-009 | compliant / مطابق | example license list reviewed by the named person |
| SEC-015-001 | unable_to_verify / قابل تأیید نیست | The setting exists only online, and no evidence was supplied. |
| SEC-015-002 | unable_to_verify / قابل تأیید نیست | The setting exists only online, and no evidence was supplied. |
| SEC-015-003 | unable_to_verify / قابل تأیید نیست | Pipeline files are outside the authorized scope. |
| SEC-015-004 | unable_to_verify / قابل تأیید نیست | Pipeline files are outside the authorized scope. |
| SEC-015-005 | unable_to_verify / قابل تأیید نیست | Pipeline files are outside the authorized scope. |
| SEC-015-006 | unable_to_verify / قابل تأیید نیست | Pipeline files are outside the authorized scope. |
| SEC-015-007 | unable_to_verify / قابل تأیید نیست | Pipeline files are outside the authorized scope. |
| SEC-015-008 | unable_to_verify / قابل تأیید نیست | Pipeline files are outside the authorized scope. |
| SEC-015-009 | unable_to_verify / قابل تأیید نیست | Pipeline files are outside the authorized scope. |
| SEC-015-010 | unable_to_verify / قابل تأیید نیست | Pipeline files are outside the authorized scope. |
| SEC-016-001 | compliant / مطابق | src/events: approved list compared with every route |
| SEC-016-002 | compliant / مطابق | src/events: one structure; synthetic request followed by its reference |
| SEC-016-003 | compliant / مطابق | src/events: made-up private values missing from every output |
| SEC-016-004 | unable_to_verify / قابل تأیید نیست | Log storage is managed outside the authorized scope. |
| SEC-016-005 | unable_to_verify / قابل تأیید نیست | Log storage is managed outside the authorized scope. |
| SEC-016-006 | compliant / مطابق | src/events: synthetic serious event reached the mock recipient and backup |
| SEC-016-007 | compliant / مطابق | src/events: repeated alerts grouped; new serious event still sent |
| SEC-016-008 | compliant / مطابق | src/events: stopped collector raised a separate warning |
| SEC-016-009 | compliant / مطابق | example detection test dated 2026-01-05 |
| SEC-016-010 | unable_to_verify / قابل تأیید نیست | example project has no approved admin panel alert view |
| SEC-016-011 | unable_to_verify / قابل تأیید نیست | example project has no approved honeypot list |
| SEC-017-001 | compliant / مطابق | example recovery plan lists parts, RPO, RTO and order |
| SEC-017-002 | unable_to_verify / قابل تأیید نیست | Backup jobs and copies are outside the authorized scope, and no evidence was supplied. |
| SEC-017-003 | unable_to_verify / قابل تأیید نیست | Backup jobs and copies are outside the authorized scope, and no evidence was supplied. |
| SEC-017-004 | unable_to_verify / قابل تأیید نیست | Backup jobs and copies are outside the authorized scope, and no evidence was supplied. |
| SEC-017-005 | unable_to_verify / قابل تأیید نیست | Backup jobs and copies are outside the authorized scope, and no evidence was supplied. |
| SEC-017-006 | unable_to_verify / قابل تأیید نیست | Backup jobs and copies are outside the authorized scope, and no evidence was supplied. |
| SEC-017-007 | unable_to_verify / قابل تأیید نیست | Backup jobs and copies are outside the authorized scope, and no evidence was supplied. |
| SEC-017-008 | compliant / مطابق | example recovery steps reviewed by a second person |
| SEC-018-001 | not_applicable / مرتبط نیست | The project takes no online payment and holds no balance; synthetic orders are paid on delivery. |
| SEC-018-002 | not_applicable / مرتبط نیست | The project takes no online payment and holds no balance; synthetic orders are paid on delivery. |
| SEC-018-003 | not_applicable / مرتبط نیست | The project takes no online payment and holds no balance; synthetic orders are paid on delivery. |
| SEC-018-004 | not_applicable / مرتبط نیست | The project takes no online payment and holds no balance; synthetic orders are paid on delivery. |
| SEC-018-005 | not_applicable / مرتبط نیست | The project takes no online payment and holds no balance; synthetic orders are paid on delivery. |
| SEC-018-006 | not_applicable / مرتبط نیست | The project takes no online payment and holds no balance; synthetic orders are paid on delivery. |
| SEC-018-007 | not_applicable / مرتبط نیست | The project takes no online payment and holds no balance; synthetic orders are paid on delivery. |
| SEC-018-008 | not_applicable / مرتبط نیست | The project takes no online payment and holds no balance; synthetic orders are paid on delivery. |
| SEC-018-009 | not_applicable / مرتبط نیست | The project takes no online payment and holds no balance; synthetic orders are paid on delivery. |
| SEC-018-010 | not_applicable / مرتبط نیست | The project takes no online payment and holds no balance; synthetic orders are paid on delivery. |
| SEC-018-011 | not_applicable / مرتبط نیست | The project takes no online payment and holds no balance; synthetic orders are paid on delivery. |
| SEC-019-001 | compliant / مطابق | example personal data list matches the fields in src/ |
| SEC-019-002 | compliant / مطابق | src/: every personal field has an approved use |
| SEC-019-003 | compliant / مطابق | src/admin: access test passed; hidden fields missing from raw answers |
| SEC-019-004 | not_applicable / مرتبط نیست | The project sends no personal data to an outside company or tool. |
| SEC-019-005 | not_applicable / مرتبط نیست | No optional tracking, marketing or consent-based use exists. |
| SEC-019-006 | unable_to_verify / قابل تأیید نیست | User data requests are handled outside the authorized scope. |
| SEC-019-007 | unable_to_verify / قابل تأیید نیست | Deletion works in src/, but logs and backups could not be checked. |
| SEC-019-008 | compliant / مطابق | src/web: no tracking tool; only named security events are sent |
| SEC-019-009 | compliant / مطابق | tests/: synthetic people and reserved example domains only |
| SEC-019-010 | compliant / مطابق | example notice steps name the decision maker and contacts |
| SEC-020-001 | compliant / مطابق | example threat model reviewed with the current routes |
| SEC-020-002 | compliant / مطابق | example test plan links High and Critical controls to tests |
| SEC-020-003 | compliant / مطابق | example offline checks found each harmless test pattern |
| SEC-020-004 | compliant / مطابق | tests/: access test covers each role and important workflow |
| SEC-020-005 | compliant / مطابق | every finding has an owner, decision and status |
| SEC-020-006 | compliant / مطابق | FND-0001: original test failed before the fix and passed after it |
| SEC-020-007 | compliant / مطابق | example contact list and backup leader tested with mock contacts |
| SEC-020-008 | compliant / مطابق | example containment and return practiced in the local environment |
| SEC-020-009 | compliant / مطابق | example evidence record names source, time and readers |
| SEC-020-010 | compliant / مطابق | example exercise dated 2026-01-05; improvements have owners |
| SEC-021-001 | not_applicable / مرتبط نیست | No AI library, provider call or model file was found in src/. |
| SEC-021-002 | not_applicable / مرتبط نیست | No AI library, provider call or model file was found in src/. |
| SEC-021-003 | not_applicable / مرتبط نیست | No AI library, provider call or model file was found in src/. |
| SEC-021-004 | not_applicable / مرتبط نیست | No AI library, provider call or model file was found in src/. |
| SEC-021-005 | not_applicable / مرتبط نیست | No AI library, provider call or model file was found in src/. |
| SEC-021-006 | not_applicable / مرتبط نیست | No AI library, provider call or model file was found in src/. |
| SEC-021-007 | not_applicable / مرتبط نیست | No AI library, provider call or model file was found in src/. |
| SEC-021-008 | not_applicable / مرتبط نیست | No AI library, provider call or model file was found in src/. |
| SEC-021-009 | not_applicable / مرتبط نیست | No AI library, provider call or model file was found in src/. |
| SEC-021-010 | not_applicable / مرتبط نیست | No AI library, provider call or model file was found in src/. |
| SEC-021-011 | not_applicable / مرتبط نیست | No AI library, provider call or model file was found in src/. |
| SEC-021-012 | not_applicable / مرتبط نیست | No AI library, provider call or model file was found in src/. |

## Inputs / ورودی‌ها

| ID | Input / ورودی | Result / نتیجه | Details / جزئیات |
|---|---|---|---|
| INP-0001 | POST /login: email, password | safe / مصون | src/login: limiter and validation run first |
| INP-0002 | POST /otp/verify: code | finding / یافته | FND-0001; Count was stored per challenge only. |
| INP-0003 | POST /coupon: code | finding / یافته | FND-0002; No limiter call. |
| INP-0004 | POST /recovery: email | not_checked / بررسی نشده | The recovery service code is outside the authorized scope. |
| INP-0005 | GET /orders/{id}: order ID | safe / مصون | src/orders: owner is part of the lookup; access test passed |
| INP-0006 | POST /orders: items, repeat key | safe / مصون | src/api: structure checked; repeat creates one order |
| INP-0007 | POST /admin/roles: user, role | safe / مصون | src/admin: assignment rule checked on the server |

## Findings / یافته‌ها

### FND-0001 — A new challenge resets the OTP failure count

- **Status / وضعیت:** verified / تأیید نهایی — **urgent / عاجل**
- **Reported / زمان گزارش:** 2026-01-06T09:00:00Z
- **Controls / کنترول‌ها:** SEC-001-003
- **Severity / شدت:** 20 Critical (risk_matrix, 4 × 5). Reachable by untrusted users in the synthetic live system; account takeover is possible.
- **Proof / اثبات:** tested / آزمایش‌شده. A local test with a synthetic account exceeded the approved limit.
- **Can be reached / قابل دسترس:** yes / بلی
- **Attacker can control it / قابل کنترول توسط مهاجم:** yes / بلی
- **Attacker's gain / دستاورد مهاجم:** Access to another user's account.
- **Same mistake elsewhere / همان اشتباه در جای دیگر:** search done / جستجو شد: yes / بلی. Searched every counter key in src/; no other per-challenge count found. —
- **Affected / بخش‌های متأثر:** src/otp
- **Evidence / شواهد:** A local test exceeded the approved limit by requesting new challenges.
- **Impact / تأثیر:** An attacker with the password could keep guessing codes.
- **Proposed fix / اصلاح پیشنهادی:** Keep a wider failure count per account.
- **Required tests / آزمایش‌های لازم:** SEC-001-003-N4; SEC-001-003-P1
- **Approval record / ثبت تأیید:** APR-0001
- **Changes / تغییرات:** src/otp: added an account-wide failure count
- **Test results / نتایج آزمایش:** SEC-001-003-N4: pass / موفق (synthetic test log); SEC-001-003-P1: pass / موفق (synthetic test log)
- **Remaining risk / خطر باقی‌مانده:** —

### FND-0002 — Coupon checks have no limit

- **Status / وضعیت:** deferred / به تعویق افتاده
- **Reported / زمان گزارش:** 2026-01-06T11:00:00Z
- **Controls / کنترول‌ها:** SEC-001-009
- **Severity / شدت:** pending / در انتظار. Coupon value and code length are not known yet.
- **Proof / اثبات:** code_only / تنها از روی کد. No limiter call was found on the route; no guessing test was run.
- **Can be reached / قابل دسترس:** yes / بلی
- **Attacker can control it / قابل کنترول توسط مهاجم:** yes / بلی
- **Attacker's gain / دستاورد مهاجم:** Possible use of coupons issued to others; value unknown.
- **Same mistake elsewhere / همان اشتباه در جای دیگر:** search done / جستجو شد: yes / بلی. Compared all routes in src/ with the limiter list; no other gap found. —
- **Affected / بخش‌های متأثر:** src/coupon
- **Evidence / شواهد:** No limiter call on the coupon route.
- **Impact / تأثیر:** Coupon codes could be guessed automatically.
- **Proposed fix / اصلاح پیشنهادی:** Add an approved limit per account.
- **Required tests / آزمایش‌های لازم:** coupon-limit-boundary
- **Approval record / ثبت تأیید:** APR-0002
- **Changes / تغییرات:** —
- **Test results / نتایج آزمایش:** —
- **Remaining risk / خطر باقی‌مانده:** Coupon guessing remains possible.

**Critical exceptions / استثناهای حیاتی:** EXC-0001

## Remaining risks / خطرهای باقی‌مانده

- Account recovery was not checked.
- Coupon checks still have no limit.
- Direct administrator access to the database was not checked.
- Repository protection, the pipeline, running versions and server administrator access were not checked.
- Backups, restore, log protection and user data requests were not checked.
