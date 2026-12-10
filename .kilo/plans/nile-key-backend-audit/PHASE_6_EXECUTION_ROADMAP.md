# Nile Key — Phase 6: Execution Roadmap

**الحالة:** Draft — خارطة تنفيذ؛ قرار التنفيذ النهائي للمالك.
**المرجع:** `MASTER_PLAN.md` (المرحلة 6) + نتائج المراحل 1–5.
**دلالات:** `[Existing]` = موجود، `[Proposed — New]` = مقترح إنشاؤه، `[Needs Verification]` = يحتاج تحقق.

## 1) مجموعات العمل (5)
- **G1 Core/DB:** T-001, T-002.
- **G2 Auth:** T-003, T-004.
- **G3 Suppliers/Orders:** T-005..T-011.
- **G4 Integrations/Background:** T-012..T-014.
- **G5 WS/Reports:** T-015, T-016.

## 2) البطاقات (16)

### T-001
1. **Task ID:** T-001.
2. **Task Name:** تثبيت المحوّل/المخطط.
3. **Objective:** تثبيت طبقة DB على المحوّل المعتمد.
4. **Scope & Description:** تثبيت `db_adapter`/`database` دون تغيير الواجهات.
5. **Architecture Unit:** Database.
6. **Functions & Capabilities:** FN-031؛ DB/Adapter.
5. **Target Files:** `backend/app/core/database.py` [Existing]، `backend/app/core/db_adapter.py` [Existing].
7. **Dependencies:** —.
8. **Priority:** عالية.
9. **Execution Complexity:** متوسط.
11. **Tests & Verification:** SQLite + Fake PG.
12. **Acceptance Criteria:** 40 جدول/481 عمود/19 FK.
13. **Risks & Precautions:** RISK-001/013.

### T-002
1. **Task ID:** T-002.
2. **Task Name:** حارس `init_db` SQLite فقط.
3. **Objective:** توثيق no-op على PG.
4. **Scope & Description:** إبقاء `init_db` SQLite-only.
5. **Architecture Unit:** Database.
6. **Functions & Capabilities:** FN-031.
7. **Target Files:** `backend/app/core/database.py` [Existing].
8. **Dependencies:** T-001.
9. **Priority:** عالية.
10. **Execution Complexity:** خفيف.
11. **Tests & Verification:** skip PG.
12. **Acceptance Criteria:** لا DDL PG.
13. **Risks & Precautions:** RISK-001.

### T-003
1. **Task ID:** T-003.
2. **Task Name:** توحيد Auth/CSRF.
3. **Objective:** توحيد المصادقة/التفويض.
4. **Scope & Description:** `auth.py`/`csrf.py`/`security.py`.
5. **Architecture Unit:** Authentication.
6. **Functions & Capabilities:** FN-027؛ Credentials/CSRF.
7. **Target Files:** `backend/app/routers/auth.py` [Existing]، `csrf.py` [Existing]، `security.py` [Existing].
8. **Dependencies:** T-001.
9. **Priority:** عالية.
10. **Execution Complexity:** متوسط.
11. **Tests & Verification:** login/refresh/roles.
12. **Acceptance Criteria:** Bearer/Cookie.
13. **Risks & Precautions:** RISK-007.

### T-004
1. **Task ID:** T-004.
2. **Task Name:** إصلاح CORS/Auth.
3. **Objective:** معالجة 006/007.
4. **Scope & Description:** CORS + `auth.py:180`.
5. **Architecture Unit:** Authentication.
6. **Functions & Capabilities:** FN-027/كل.
7. **Target Files:** `backend/main.py` [Existing]، `backend/app/routers/auth.py` [Existing].
8. **Dependencies:** T-003.
9. **Priority:** حرجة.
10. **Execution Complexity:** خفيف.
11. **Tests & Verification:** CORS/refresh.
12. **Acceptance Criteria:** no 500/401.
13. **Risks & Precautions:** RISK-006/007.

### T-005
1. **Task ID:** T-005.
2. **Task Name:** Suppliers.
3. **Objective:** إدارة الموردين.
4. **Scope & Description:** CRUD/accreditations.
5. **Architecture Unit:** Suppliers.
6. **Functions & Capabilities:** FN-001/002.
7. **Target Files:** `backend/app/routers/suppliers.py` [Existing]، `backend/app/services/supplier.py` [Existing].
8. **Dependencies:** T-001.
9. **Priority:** عالية.
10. **Execution Complexity:** متوسط.
11. **Tests & Verification:** CRUD.
12. **Acceptance Criteria:** Suppliers: 161؛ Supplier Accreditations: 115؛ Supplier Accreditation Crops: 325.
13. **Risks & Precautions:** لا ينطبق.
14. **Acceptance Source Note:** الأعداد (161/115/325) أعداد سجلات فعلية مأخوذة من قاعدة SQLite المرجعية داخل حاوية Docker `nile-key22-backend-1` (وحدة `nile-key22_db-data`، المسار `/app/data/nile_key.db`)، وليست قيم تسلسلات؛ قيمة `seq` للموردين (163) هي أكبر معرّف ولا تُستخدم في معايير القبول.

### T-006
1. **Task ID:** T-006.
2. **Task Name:** Customers.
3. **Objective:** إدارة العملاء.
4. **Scope & Description:** CRUD/import.
5. **Architecture Unit:** Orders & Operations.
6. **Functions & Capabilities:** FN-003/004.
7. **Target Files:** `backend/app/routers/customers.py` [Existing]، `backend/app/services/customer.py` [Existing]، `backend/app/schemas/customer.py` [Existing].
8. **Dependencies:** T-001.
9. **Priority:** عالية.
10. **Execution Complexity:** ثقيل.
11. **Tests & Verification:** import.
12. **Acceptance Criteria:** 1/1/1 — customer_source_batches: دفعة استيراد واحدة؛ customer_raw_records: سجل خام واحد؛ customers: عميل واحد يُنشأ بنجاح بعد تأكيد الاستيراد (دورة استيراد ناجحة لصف واحد).
13. **Risks & Precautions:** لا ينطبق.
14. **Acceptance Source Note:** اعتمد مالك المشروع تعريف 1/1/1 أعلاه بعد مراجعة نتائج الفحص الجنائي لـT-006 بتاريخ 2026-12-05.
15. **Status:** مكتملة.
16. **Closure Evidence:**
    - استكمال اختبارات FN-003 وFN-004.
    - إضافة 8 اختبارات جديدة واجتيازها جميعًا.
    - اختبار معيار القبول 1/1/1: PASS.
    - فحص حالات الفشل العشر: لم يثبت ارتباط أي منها بتغييرات T-006، وأسبابها موجودة في Git baseline.
    - لم يُكتشف عيب إنتاجي جديد.
17. **Separate Test Issues (خارج نطاق T-006):** حالات الفشل العشر (5 ORM + 5 Service) ناتجة عن تعارض هدف patch مع الاستيراد المحلي، وغياب جدول users في _init_db، وتوقّعات قديمة حول name_en/رسالة الحذف؛ ولم تُعَد تشغيل نسخة HEAD لإثبات فشلها تاريخيًا.

### T-007
1. **Task ID:** T-007.
2. **Task Name:** Invoices.
3. **Objective:** دورة حياة الفاتورة.
4. **Scope & Description:** CRUD/validate.
5. **Architecture Unit:** Orders & Operations.
6. **Functions & Capabilities:** FN-005.
7. **Target Files:** `backend/app/routers/invoice.py` [Existing]، `services/invoice.py` [Existing].
8. **Dependencies:** T-001.
9. **Priority:** عالية.
10. **Execution Complexity:** متوسط.
11. **Tests & Verification:** CRUD.
12. **Acceptance Criteria:** tax.
13. **Risks & Precautions:** لا ينطبق.
14. **Status:** مكتملة.
15. **Closure Evidence:**
    - إصلاح ترقيم صفحات الفواتير وتمرير `skip/limit` بصورة صحيحة.
    - إصلاح إعادة حساب `tax_amount` و`total` عند تعديل `subtotal` أو `tax_rate`.
    - التحقق من صحة التحديث الجزئي.
    - اجتياز اختبارات ORM السبعة.
    - اجتياز اختبارات API العشرة.
    - اجتياز 17 اختبار خدمة.
    - مراجعة مستقلة من Code Reviewer بحكم PASS WITH OBSERVATIONS.
16. **Separate Test Issues (خارج نطاق T-007):** اختباران قائمان فشلا بسبب عدم توافق الـMocks مع استخدام `conn.execute` بدلًا من `cursor.execute`. سبب المشكلة موجود في Git baseline، لكن لم تُعَد تشغيل نسخة HEAD لإثبات الفشل تاريخيًا. لا تُحسب هذه الاختبارات عيبًا إنتاجيًا أو مانعًا للإغلاق.

### T-008
1. **Task ID:** T-008.
2. **Task Name:** Customs.
3. **Objective:** HS/declarations.
4. **Scope & Description:** CRUD.
5. **Architecture Unit:** Orders & Operations.
6. **Functions & Capabilities:** FN-006/007.
7. **Target Files:** `customs.py` [Existing].
8. **Dependencies:** T-001.
9. **Priority:** مهمة.
10. **Execution Complexity:** متوسط.
11. **Tests & Verification:** HS.
12. **Acceptance Criteria:** 13/0.
13. **Risks & Precautions:** لا ينطبق.
14. **Status:** مكتملة.
15. **Closure Evidence:**
    - إصلاح قراءة `vat_rate` من العمود الصحيح في جدول `hs_codes`.
    - إصلاح حفظ `documents` بصيغة JSON صحيحة واستعادتها كقائمة.
    - نجاح اختبارات SQLite الحقيقية الخمسة.
    - نجاح اختبارات API التسعة.
    - نجاح 19 اختبار خدمة.
    - اجتياز معيار القبول: `hs_codes = 13` و`customs_declarations = 0`.
    - مراجعة مستقلة من Code Reviewer بحكم `PASS WITH OBSERVATIONS`.
    - لا توجد عيوب إنتاجية متبقية ضمن نطاق T-008.
16. **Separate Test Issue (خارج نطاق T-008):** يوجد اختبار خدمة قديم فاشل بسبب عدم توافق Mock مع استخدام `conn.execute` بدل `cursor.execute`. سبب التعارض موجود في Git baseline، لكن لم تُعَد تجربة نسخة HEAD لإثبات الفشل تاريخيًا. لا يُعد ذلك عيبًا إنتاجيًا أو مانعًا للإغلاق.

### T-009
1. **Task ID:** T-009.
2. **Task Name:** Shipping.
3. **Objective:** الشحن/الملصقات.
4. **Scope & Description:** rates/labels/tracking.
5. **Architecture Unit:** Orders & Operations.
6. **Functions & Capabilities:** FN-008/009/010.
7. **Target Files:** `backend/app/routers/shipping.py` [Existing]، `services/shipping/__init__.py` [Existing].
8. **Dependencies:** T-001, T-003.
9. **Priority:** حرجة.
10. **Execution Complexity:** ثقيل.
11. **Tests & Verification:** rates/labels.
12. **Acceptance Criteria:** 0/0/0.
13. **Risks & Precautions:** RISK-003.
14. **Status:** مكتملة.
15. **Closure Evidence:**
    - إضافة 3 اختبارات SQLite حقيقية للملصقات والتتبع ومعيار القبول.
    - نجاح الاختبارات الثلاثة.
    - التحقق من استمرار بيانات الملصقات وربطها بالشحنات.
    - التحقق من استمرار تحديث حالة التتبع.
    - اجتياز معيار القبول `0/0/0`: صفر مزودين، صفر أسعار عند غياب المزودين، وصفر ملصقات.
    - مراجعة مستقلة من Code Reviewer بحكم `PASS WITH OBSERVATIONS`.
    - عدم وجود عيوب إنتاجية متبقية ضمن نطاق T-009.
16. **Separate Test Issues (خارج نطاق T-009):** توثيق الاختبارات الأربعة القديمة التي فشلت بسبب عدم توافق Mocks مع استخدام `get_db_connection`. سبب التعارض موجود في Git baseline، لكن لم تُعَد تجربة HEAD لإثبات الفشل تاريخيًا. لا تُحسب هذه الاختبارات عيوبًا إنتاجية أو موانع للإغلاق.
17. **Deferred Items:**
    - تخزين الملصقات محليًا يبقى كما هو حاليًا.
    - الانتقال إلى Object Storage مؤجل إلى T-016.
    - التعريفات المكررة والملف الميت خارج نطاق T-009.

### T-010
1. **Task ID:** T-010.
2. **Task Name:** Export Workflow.
3. **Objective:** سير التصدير.
4. **Scope & Description:** transitions.
5. **Architecture Unit:** Orders & Operations.
6. **Functions & Capabilities:** FN-013.
7. **Target Files:** `workflow.py` [Existing]، `workflow_validation.py` [Existing].
8. **Dependencies:** T-001, T-009.
9. **Priority:** حرجة.
10. **Execution Complexity:** ثقيل.
11. **Tests & Verification:** transitions.
12. **Acceptance Criteria:** 0/0.
13. **Risks & Precautions:** RISK-011/013.
14. **Status:** مكتملة.
15. **Closure Evidence:**
    - إضافة 4 اختبارات SQLite حقيقية لاستمرارية بيانات Workflow.
    - نجاح الاختبارات الأربعة.
    - التحقق من إنشاء واسترجاع وتحديث سير العمل.
    - التحقق من حفظ انتقال الحالة `delivered → completed` و`completed_at`.
    - التحقق من إدراج عناصر Workflow وربطها بسير العمل وحفظ `metadata`.
    - اجتياز معيار القبول: `export_workflows = 0` و`export_workflow_items = 0`.
    - مراجعة مستقلة من Code Reviewer بحكم `PASS WITH OBSERVATIONS`.
    - عدم اكتشاف عيوب إنتاجية متبقية ضمن نطاق T-010.
16. **Separate Test Issues (خارج نطاق T-010):** توثيق الاختبارات الثلاثة القديمة الفاشلة:
    - `test_add_export_workflow_item_authorized`: فشل إنشاء العميل المرتبط باختبار API بسبب استجابة Customer 400.
    - `test_create_workflow_success`: عدم توافق Mock مع مسار `connection()` الفعلي.
    - `test_add_workflow_item_success`: عدم توافق Mock مع مسار `connection()` الفعلي.
    الأسباب مرتبطة بـCustomer أو بإعداد الاختبارات، وليست بتغييرات T-010. لم تُعَد تجربة Git HEAD لإثبات الفشل تاريخيًا، ولذلك لا تصفها بأنها إخفاقات تاريخية مثبتة.

### T-011
1. **Task ID:** T-011.
2. **Task Name:** Export Readiness.
3. **Objective:** تقرير الجاهزية.
4. **Scope & Description:** analyze.
5. **Architecture Unit:** Orders & Operations.
6. **Functions & Capabilities:** FN-014؛ Knowledge/LLM.
7. **Target Files:** Service: `backend/app/services/export_readiness.py` [Existing]؛ Router: `backend/app/routers/export_readiness.py` [Existing]؛ Schemas: معرّفة داخل ملف الخدمة (لا يوجد ملف Schemas مستقل)؛ Tests: `backend/tests/agent/test_export_readiness.py`.
8. **Dependencies:** T-001.
9. **Priority:** مهمة.
10. **Execution Complexity:** ثقيل.
11. **Tests & Verification:** analyze.
12. **Acceptance Criteria:**
    - إنتاج تقرير يتضمن الأقسام الأربعة: Regulatory، Market Access، Logistics، Trade Context.
    - إنتاج Checklist وتوصية نهائية.
    - إظهار ملاحظة جودة البيانات `data_quality_note`.
    - التعامل الصحيح مع غياب مصادر البيانات أو فشلها دون اختلاق بيانات أو تقديم نتائج غير متاحة كحقائق مؤكدة.
13. **Risks & Precautions:** RISK-014 — قد تحتوي بيانات FAOSTAT على قيم مقنّعة/`placeholders؛ يجب عدم تقديم البيانات غير الموثوقة كحقائق مؤكدة؛ تطوير مزودي المعرفة وآليات Fallback والتحقق من المصادر ضمن T-012.
14. **Scope Boundary (T-011 vs T-012):** T-011 = منطق تحليل جاهزية التصدير وإنتاج التقرير والتوصية؛ T-012 = مزودو LLM/Knowledge وتكاملاتهم وآليات Fallback والتحقق من المصادر. لا توسّع نطاق T-011 ليشمل تطوير مزودي المعرفة.
15. **Status:** مكتملة.
16. **Closure Evidence:**
    - نجاح الاختبارات الأربعة الجديدة.
    - نجاح مجموعة الاختبارات: 11/11.
    - إنتاج الأقسام الأربعة المطلوبة.
    - وجود Checklist والتوصية النهائية.
    - ظهور `data_quality_note`.
    - التعامل الصحيح مع غياب المصادر وفشلها دون اختلاق بيانات.
    - مراجعة Code Reviewer النهائية بحكم PASS.
17. **Separate Observations:** تصحيح عدد الاختبارات القديمة: 7 قديمة + 4 جديدة = 11.
18. **Scope Boundary (T-012):** يبقى تطوير مزودي Knowledge/LLM وFallback والتحقق من المصادر ضمن T-012.

### T-012
1. **Task ID:** T-012.
2. **Task Name:** LLM/Knowledge.
3. **Objective:** مزودو المعرفة.
4. **Scope & Description:** providers.
5. **Architecture Unit:** Integrations.
6. **Functions & Capabilities:** FN-014/017/018/021؛ LLM/Knowledge.
7. **Target Files:** `backend/app/agent/llm/provider.py` [Existing]، `knowledge/orchestrator.py` [Existing].
8. **Dependencies:** T-001.
9. **Priority:** مهمة.
10. **Execution Complexity:** ثقيل.
11. **Tests & Verification:** providers.
12. **Acceptance Criteria:** fallback.
13. **Risks & Precautions:** RISISKS-008/012.
14. **Status:** مكتملة.
15. **Closure Evidence:**
    - تنفيذ Knowledge Provider Registry وإدارة المزودين.
    - تنفيذ Knowledge Orchestrator: التصنيف والتوجيه والاستعلام المتوازي وترتيب النتائج وإزالة التكرار وحل التعارض وتجميع النتائج.
    - تنفيذ LLM Registry وGemini Provider.
    - تنفيذ مزودي Knowledge الخارجيين مع اشتراط الإعدادات والمفاتيح.
    - تنفيذ آليات Fallback بين المزودين.
    - التأكد من توافق تمرير Metadata داخل Orchestrator.
    - إصلاح فقدان القيم الصفرية في FAOSTAT (`0` و`0.0` و`"0"`).
    - إضافة `metadata.value` و`metadata.data_quality_status`.
    - اعتماد حالات الجودة الثلاث: `available` و`flagged` و`unavailable`.
    - الحفاظ على `flag` و`flag_description` والقيمة الأصلية ومعلومات المصدر.
    - نجاح 22 حالة اختبار FAOSTAT.
    - نجاح 18 اختبار Orchestrator إضافيًا.
    - إجمالي اختبارات الإصلاح والتحقق: 40 passed، 0 failed، 0 skipped.
    - مراجعة مستقلة نهائية بحكم PASS.
    - اعتماد RISK-014 بحالة Resolved على مستوى طبقة البيانات.
    - عدم وجود عيوب إنتاجية مانعة متبقية ضمن نطاق T-012.
16. **Separate Observations (خارج نطاق الإغلاق):**
    - RISK-008: غير منطبق على T-012؛ يتعلق بتوافق Memory/WebSocket مع PostgreSQL، ويظل خارج المهمة.
    - RISK-012: مفتوح وغير مانع؛ يتعلق بأثر الحزم الثقيلة على الأداء وزمن الإقلاع، ويُؤجل كتحسين لاحق.
    - الاتصال الحقيقي بمزودي Knowledge وGemini غير مثبت؛ توجد تطبيقات اتصال فعلية مشروطة بالإعدادات والمفاتيح، لكن الاختبارات الحالية لا تثبت نجاح الاتصال بالخدمات الخارجية.
    - لا توجد اختبارات تكامل حقيقية مع الخدمات الخارجية ضمن هذه المهمة.
17. **RISK-014 — الإغلاق:** الحالة Resolved؛ الإصلاح يحافظ على الصفر كقيمة صحيحة، يميّز صراحةً بين المتاح/المعلّم/غير المتاح، لا يخترع دلالات لأعلام FAOSTAT، ويمرّر حالة الجودة إلى نتائج Knowledge Orchestrator.
18. **Scope Boundary:** T-011 تظل مكتملة دون إعادة فتح؛ لا تُوسّع T-012 لتشمل تحسين `data_quality_note` في T-011؛ لا تُعالّج RISK-008 أو RISK-012 ضمن T-012؛ لا تغيير نطاق T-013 أو اعتماداتها.

### T-013
1. **Task ID:** T-013.
2. **Task Name:** Credentials.
3. **Objective:** إدارة الأسرار.
4. **Scope & Description:** store.
5. **Architecture Unit:** Integrations.
6. **Functions & Capabilities:** FN-008/010/026.
7. **Target Files:** `backend/app/core/credentials/credential_store.py` [Existing].
8. **Dependencies:** T-001.
9. **Priority:** مهمة.
10. **Execution Complexity:** متوسط.
11. **Tests & Verification:** store.
12. **Acceptance Criteria:**
    - إنشاء `CredentialStore` جديد دون أي بيانات اعتماد مسجلة.
    - عدد بيانات الاعتماد عند الإنشاء = 0.
    - عدم إضافة أسرار تلقائيًا أثناء التهيئة.
    - إضافة بيانات الاعتماد فقط عبر استدعاء `register` الصريح أثناء تشغيل التطبيق.
13. **Risks & Precautions:** لا ينطبق.
14. **Status:** مكتملة.
15. **Closure Evidence:**
    - فحص `CredentialStore` والتأكد من تنفيذ التسديل والاسترجاع وعرض المصادر.
    - دعم أنواع Credentials الثلاثة: `ApiKeyCredential` و`UsernamePasswordCredential` و`ClientIdSecretCredential`.
    - نجاح اختبار دورة حياة المخزن الجديد.
    - التحقق من `list_all() == []` عند الإنشاء.
    - التحقق من `list_sources() == {}` عند الإنشاء.
    - إثبات عدم إضافة أسرار تلقائيًا.
    - إثبات أن إضافة الأسرار تتم عبر `register` الصريح.
    - نجاح استرجاع بيانات الاعتماد بعد التسديل.
    - نجاح الاختبارات: 35 في `test_credentials.py` و 5 في `test_provider_activation.py`.
    - الإجمالي: 40 passed، 0 failed، 0 skipped.
    - مراجعة مستقلة من Code Reviewer بحكم PASS WITH OBSERVATIONS.
    - عدم وجود عيوب برمجية مانعة ضمن نطاق T-013.
16. **Separate Observations (ملاحظات غير مانعة):**
    - تخزين بيانات الاعتماد في ذاكرة التطبيق دون تشفير.
    - تحديث بيانات الاعتماد يتم عبر إعادة التسديل واستبدال القيمة السابقة.
    - عدم وجود وظائف `delete` و`exists`.
    - عدم وجود إدارة مفاتيح تشفير، لعدم وجود تشفير في التصميم الحالي.
    - FN-010 (قوالب الطرود) لا يوجد دليل على استخدامها المباشر لـCredentialStore.
    هذه ملاحظات تصميمية خارج النطاق المعتمد، ولا تمثل موانع للإغلاق.
17. **Scope Boundary:** عدم إضافة وظائف تشفير أو حذف أو إدارة مفاتيح؛ عدم تغيير FN-008/FN-010/FN-026؛ الحفاظ على اعتماديات المهمة ونطاقها؛ عدم المساس ببطاقة T-014.

### T-014
1. **Task ID:** T-014.
2. **Task Name:** Schedulers.
3. **Objective:** المجدولون.
4. **Scope & Description:** jobs.
5. **Architecture Unit:** Background Jobs.
6. **Functions & Capabilities:** FN-026/030.
7. **Target Files:** `backend/app/core/eta_scheduler.py` [Existing]، `shipping_scheduler.py` [Existing].
8. **Dependencies:** T-001, T-003.
9. **Priority:** مهمة.
10. **Execution Complexity:** متوسط.
11. **Tests & Verification:** jobs.
12. **Acceptance Criteria:**
    - تهيئة ETA Scheduler وتسجيل وظيفتي ETA بصورة صحيحة.
    - تهيئة Shipping Scheduler وتسجيل وظيفة تتبع الشحنات بصورة صحيحة.
    - بدء المجدولين وإيقافهما بصورة سليمة ضمن FastAPI lifespan.
    - تنفيذ الوظائف وفق التوقيتات المحددة والتعامل الصحيح مع الأخطاء.
    - منع تكرار تنفيذ الوظيفة داخل نسخة المجدول الواحدة.
    - عدم توقف معالجة بقية الشحنات عند فشل معالجة شحنة منفردة.
    - توثيق حدود التشغيل متعدد النسخ وServerless باعتبارها مخاطر نشر مرتبطة بـRISK-004 وRISK-015.
13. **Risks & Precautions:** RISK-004/015.
14. **Status:** CLOSED.
15. **Closure Record:**
    - نتيجة مراجعة Code Reviewer: READY WITH MINOR OBSERVATIONS.
    - المعيار 1: PASS؛ المعيار 2: PASS؛ المعيار 3: PARTIAL (ربط بدء/إيقاف المجدولين داخل FastAPI lifespan مثبت بالكود، بلا اختبار تكاملي لدورة lifespan)؛ المعايير 4-7: PASS.
    - اختبارات ETA: 13/13؛ Shipping: 9/9؛ الإجمالي: 22/22 ناجحة.
    - ملاحظة تحسين مؤجلة (غير مانعة): لا يوجد اختبار تكاملي لدورة FastAPI lifespan؛ لم يُنفّذ ولا يُطلب ضمن نطاق الإغلاق الحالي.

### T-015
1. **Task ID:** T-015.
2. **Task Name:** Avatar WS.
3. **Objective:** قناة Avatar.
4. **Scope & Description:** WS.
5. **Architecture Unit:** WebSockets.
6. **Functions & Capabilities:** FN-029؛ Memory/LLM.
7. **Target Files:** `backend/app/routers/avatar_ws.py` [Existing].
8. **Dependencies:** T-001, T-003, T-012.
9. **Priority:** مهمة.
10. **Execution Complexity:** ثقيل.
11. **Tests & Verification:**
    - AC1/AC2/AC3/AC5: استخدام `TestClient.websocket_connect` لاختبار قناة WebSocket؛ محاكاة `execute_text_intent` لعزل سلوك القناة؛ اختبار الاتصالين المتزامنين والمصادقة والجلسات والرسائل وانقطاع أحد الاتصالين.
    - AC4: استخدام `execute_text_intent` الحقيقي؛ إبقاء مسار Memory وعمليات DB و`SessionManager` حقيقية؛ محاكاة مكوّن LLM/الاستدلال فقط دون محاكاة مسار Memory؛ التحقق من عدم اختلاط محتوى الذاكرة بين جلستين مختلفتين للمستخدم نفسه.
    - متطلبات: Fixtures قاعدة البيانات المعزولة والمستخدم والتوكن المتاحة؛ تعيين `main.app.state.reasoning_engine` يدويًا عند الحاجة؛ عدم تشغيل FastAPI lifespan أو المجدولات؛ عدم إجراء اتصالات فعلية بخدمات LLM الخارجية.
12. **Acceptance Criteria:**
    - دعم اتصالَي WebSocket متزامنين على الأقل في الوقت نفسه.
    - امتلاك كل اتصال مصادقة صحيحة ومعرّف `session_id` مستقل.
    - قدرة كل اتصال على إرسال الرسائل واستقبال الردود بصورة مستقلة.
    - عزل سياق الذاكرة وبيانات الجلسات بين الاتصالين، دون اختلاط المعلومات أو السياقات.
    - ألا يؤدي انقطاع أحد الاتصالين إلى تعطيل الاتصال الآخر أو التأثير في استمراره.
    - سيناريو التحقق الأساسي: اختبار اتصالين متزامنين للمستخدم نفسه، بمعرّفَي جلسة مختلفين، والتحقق من استقلال الرسائل والردود وسياق الذاكرة، ثم فصل أحد الاتصالين والتأكد من استمرار الآخر في العمل.
13. **Risks & Precautions:** RISK-005/008.
14. **Status:** CLOSED.
15. **Closure Record:**
    - الاختبارات: `backend/tests/test_avatar_ws.py` — 5 اختبارات، 5 Passed / 0 Failed / 0 Skipped، تغطية AC1–AC5.
    - AC4: يستخدم `execute_text_intent` الحقيقي وMemory/Database/SessionManager حقيقية، مع محاكاة مكوّن LLM/الاستدلال فقط.
    - مراجعة الاختبارات (Code Reviewer): PASS — AC1–AC5 جميعها PASS، لا فجوات مانعة.
    - مراجعة كود الإنتاج (Code Reviewer): PASS — AC1–AC5 جميعها PASS، عزل الذاكرة/الجلسات مثبت، لا عيوب إنتاجية مانعة.
    - ملاحظات غير مانعة: استيرادات غير مستخدمة؛ `asyncio.get_event_loop()` deprecated؛ `workflow_orchestrator` مشترك بـ`current_user={}` (نظري)؛ لا إغلاق صريح عند الخروج الطبيعي.
    - RISK-005: دعم WebSocket في الاستضافة غير محسوم — خطر نشر مرتبط بالمزود/البيئة؛ يبقى مفتوحًا ولا يمنع إغلاق T-015.
    - RISK-008: التوافق التشغيلي لـMemory/WebSocket مع PostgreSQL غير مختبر — خطر تشغيلي غير محسوم؛ يبقى مفتوحًا ولا يمنع إغلاق T-015.
    - لا يُعتبر إغلاق T-015 إغلاقًا لـRISK-005 أو RISK-008؛ تعريفاتهما وحالتهما في سجل المخاطر غير متغيّرة.

### T-016
1. **Task ID:** T-016.
2. **Task Name:** Reports/Storage & Cutover.
3. **Objective:** التقارير/التخزين والقطع.
4. **Scope & Description:** التقارير (CSV/PDF في Trade Intelligence) + التخزين (Shipping Labels فقط؛ Documents metadata؛ Trade Intelligence in-memory→DB) + Cutover (توافق SQLite/PostgreSQL محلي معزول؛ Production Cutover مؤجل).
5. **Architecture Unit:** Reports & Files.
6. **Functions & Capabilities:** FN-008/011/012/018؛ Storage.
7. **Target Files:** `backend/app/services/trade_intelligence.py` [Existing]؛ `backend/app/services/shipping/__init__.py` (labels) [Existing]؛ `backend/app/services/document.py` [Existing]؛ Object Storage [Proposed — مؤجل، لا مزود محدد].
8. **Dependencies:** T-009, T-012, T-015.
9. **Priority:** حرجة.
10. **Execution Complexity:** ثقيل.
11. **Tests & Verification:** SQLite + PostgreSQL محلي معزول (PG + SQLite)؛ الاستفادة من نتائج Neon السابقة دون إعادة Migration/نقل.
12. **Acceptance Criteria:**
    - التحقق من توليد تقارير CSV وPDF في Trade Intelligence وصحة المخرجات.
    - التحقق من دورة كتابة وقراءة واسترجاع Shipping Labels مع الحفاظ على مرجعها في DB.
    - الحفاظ على نموذج Documents الحالي دون تخزين ثنائي غير مطلوب.
    - مطابقة PostgreSQL Schema: 40 جدولًا، 481 عمودًا، 19 FK، 64 إجمالي فهارس.
   - 24 فهرسًا صريحًا: 17 CREATE INDEX، و 7 CREATE UNIQUE INDEX.
   - 40 فهرسًا أساسيًا (Primary Key) ينشئها PostgreSQL تلقائيًا.
    - التحقق من عمل العمليات المستهدفة مع SQLite وPostgreSQL المحلي المعزول.
    - الاستفادة من نتائج Neon السابقة دون إعادة الترحيل أو التحقق الشامل.
    - توثيق أن Production Cutover مؤجل حتى اعتماد بيئة الاستضافة، ولا يدخل ضمن التنفيذ الحالي.
13. **Risks & Precautions:** RISK-003/013.
14. **Status:** CLOSED.
15. **Closure Record:**
    - نتيجة المراجعة المستقلة النهائية: READY WITH MINOR OBSERVATIONS.
    - **نتائج معايير القبول:**
      - AC1 — Trade Intelligence CSV/PDF: PARTIAL (مختبر على SQLite، غير مثبت على PostgreSQL).
      - AC2 — Shipping Labels: PASS (كتابة عبر `_insert_shipping_label` و`get_label`، حفظ المراجع في DB، استرجاع البيانات الوصفية، ملف PDF في `tmp_path`).
      - AC3 — Documents Metadata CRUD: PARTIAL (مختبر على SQLite، غير مثبت على PostgreSQL).
      - AC4 — PostgreSQL Schema 40/481/19/64: PASS (24 فهرسًا صريحًا + 40 فهرس PK تلقائي).
      - AC5 — SQLite + PostgreSQL: PARTIAL (طبقة المهايئ + دورة Shipping Labels على PG حقيقي؛ بقي منطق الأعمال على SQLite).
      - AC6 — إعادة استخدام نتائج Neon: PASS (قرار توثيقي، دون إعادة Migration).
      - AC7 — تأجيل Production Cutover: PASS (مؤجل حتى اعتماد بيئة الاستضافة).
      - **ملخص:** 7 معايير قبول: 4 PASS / 3 PARTIAL.
        - PASS: AC2 وAC4 وAC6 وAC7.
        - PARTIAL: AC1 وAC3 وAC5.
    - **نتائج الاختبارات:**
      - Trade Intelligence: `test_generate_report_csv_pdf_valid` Passed (على SQLite).
      - PostgreSQL Schema: `test_schema_total_indexes_are_64` Passed — 40 جدولًا، 481 عمودًا، 19 FK، 64 إجمالي فهرس.
      - PostgreSQL Integration: `test_pg_integration.py` — 6 Passed / 0 Failed / 0 Skipped، في تشغيلين متتاليين على قاعدة اختبار معزولة.
      - Shipping Labels: مراجعة Code Reviewer PASS WITH OBSERVATIONS.
      - Documents: اختبارات CRUD الحالية Passed على SQLite.
    - **ملاحظات غير مانعة:**
      - تقارير Trade Intelligence لم تُختبر تشغيليًا على PostgreSQL.
      - عمليات CRUD للمستندات لم تُختبر تشغيليًا على PostgreSQL.
      - توافق PostgreSQL على مستوى الأعمال مثبت بواسطة دورة Shipping Labels، بالإضافة إلى اختبارات Adapter وMemory، وليس بواسطة جميع خدمات الأعمال.
    - **المخاطر والقرارات المؤجلة:**
      - RISK-003 (التخزين المحلي لملصقات الشحن): مفتوح — ينتظر اعتماد حل التخزين وبيئة الاستضافة.
      - RISK-013 (SQLite إلى PostgreSQL): غير محسوم — ينتظر اعتماد وتنفيذ Production Cutover.
      - Object Storage: مؤجل، لم يُعتمد مزود.
      - Production Cutover: مؤجل حتى اعتماد منصة الاستضافة.
      - نتائج Neon السابقة: معتمدة لإعادة الاستخدام، دون إعادة Migration.
    - **الحالة النهائية:** الإغلاق معتمد بقرار مالك المشروع، لا توسيع للنطاق، لا إعادة فتح T-001 إلى T-015، لا بدء T-017.

## 3) الأولويات والاعتماديات
- G1 → G2 → G3 → G4 → G5 → T-016.
- لا تبدأ G3 قبل T-001/002؛ G4 قبل T-003؛ G5 قبل T-009/012.

## 4) الربط بالأدلة
- FN من المرحلة 2؛ تصنيف من 3؛ مخاطر من 4؛ وحدات/ترحيل من 5.

## 5) المسائل غير المحسومة
- RISK-001/008/009/010/011/012/013/014: تبقى مفتوحة؛ أي مهمة تعتمد على قرار غير صادر `[Owner Approval]`.

## 6) ملاحظات
- `[Proposed]` — خارطة للمراجعة فقط.
- لا تنفيذ.