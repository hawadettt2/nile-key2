# Nile Key — Phase 2: User-Friendly Functional Map

**الحالة:** Draft — بانتظار مراجعة واعتماد مالك المشروع.
**المرجع:** `MASTER_PLAN.md` (المرحلة 2) + `PHASE_1_BACKEND_INVENTORY.md` (F-001..F-402).
**المنهج:** وظائف متكاملة (لا Endpoint منفرد)، بحالات متعددة المحاور.

## ملخص تنفيذي
- **المجالات الوظيفية:** 10.
- **معرفات FN المسجّلة:** 40 (FN-001..FN-040).
- **وظائف المستخدم المستقلة:** 36.
- **معرفات FN المصنّفة Internal:** 4 (FN-024, FN-034, FN-035, FN-037).
- **القدرات الداخلية المستقلة:** 12.
- **القدرات الفرعية:** 5.
- **العناصر المتداخلة/المكررة:** 1.
- **إجمالي عناصر تصنيف القدرات:** 18 (12 + 5 + 1).
- **المعرفات التاريخية/المدمجة:** 0.
- **تنبيه:** عدد FN المصنّفة Internal (4) مقياس مختلف عن عدد القدرات الداخلية المستقلة (12).
- **التصحيح:** تصنيف أساسي واحد لكل FN، وإضافة Insights، واستكمال مصفوفة التتبع لكل FN.
- **تنبيه:** لا Endpoint = شاشة Frontend؛ `agent.router` غير مسجّل.

## حالات الوظائف (متعددة المحاور)
- **أ. التنفيذ البرمجي:** Implemented / Partially Implemented / Not Implemented / Unclear.
- **ب. الربط والتفعيل:** Registered API / Internal Only / Router Not Registered / Not Wired / Frontend Entry Confirmed / Frontend Entry Not Established.
- **ج. الإعداد:** Configuration Required / External Credentials Required / Persistent Storage Required / No Special Configuration Identified / Unknown.
- **د. التحقق:** Static Analysis Only / Mock Test Covered / Integration Test Covered / Runtime Verified / Operational Status Unknown.

---

## المجال 1: الموردون

### FN-001 إدارة الموردين والتسلسل الهرمي
- **الهدف/المستخدم:** تسجيل موردين وربطهم هرميًا (owner/manager/sales إنشاء/تعديل، owner/manager حذف).
- **الاستخدام:** RBAC → `_validate_supplier_fields` → `DatabaseSession.transaction()` → `log_audit`.
- **المدخلات/النتائج:** `SupplierCreate/Update` → `Supplier`/`IdResponse`.
- **القواعد:** شركة لا parent؛ محطة/مزرعة تنتمي لشركة؛ `station_code` فريد؛ الحذف تعطيل.
- **API/Backend/DB:** `/api/v1/suppliers/*` (`suppliers.py:23-84`) — `supplier.py:25-226` (F-013/F-014) — `suppliers`.
- **الحالة:** Implemented / Registered API / No Special Config / Integration Test Covered.

### FN-002 اعتمادات الموردين والتحقق
- **الهدف/المستخدم:** إدارة الاعتمادات والمحاصيل (owner/manager/sales إنشاء، owner/manager تحقق/حذف).
- **الاستخدام:** إنشاء `unverified` → ربط المحاصيل → `/verify` (source_document/reference + validity_date).
- **المدخلات/النتائج:** `SupplierAccreditation*` → `IdResponse`/`MessageResponse`.
- **API/Backend/DB:** `/api/v1/suppliers/{id}/accreditations` و`/verify` (`suppliers.py:89-148`) — `supplier.py:231-416` (F-014).
- **الحالة:** Implemented / Registered API / No Special Config / Integration Test Covered.

## المجال 2: العملاء

### FN-003 CRUD العملاء والمنتجات والأدلة
- **الهدف/المستخدم:** إدارة العملاء (إنشاء/تعديل owner/manager/sales، حذف owner).
- **الاستخدام:** `name`+`name_en` → `customers` (+منتجات/أدلة) → `log_audit`.
- **المدخلات/النتائج:** `CustomerCreate/Update`/dict → `Customer`/`IdResponse`.
- **API/Backend/DB:** `/api/v1/customers/*` (`customers.py:99-198`) — `customer.py:31-465` (F-015/F-016) — `customers`,`customer_products`,`customer_evidence`.
- **الحالة:** Implemented / Registered API / No Special Config / Integration Test Covered.

### FN-004 استيراد العملاء (preview→review→confirm)
- **الهدف/المستخدم:** استيراد دفعات (owner/manager/sales؛ cleanup owner/manager).
- **الاستخدام:** preview (batches+raw) → review → confirm (duplicate_policy) → cleanup.
- **المدخلات/النتائج:** `UploadFile` csv/xlsx + `ImportConfirmRequest`.
- **API/Backend/DB:** `/api/v1/customers/import/*` (`customers.py:201-242`) — `customer.py:467-1002` (F-016).
- **الحالة:** Implemented / Registered API / No Special Config / Integration Test Covered.

## المجال 3: الفواتير

### FN-005 دورة حياة الفاتورة
- **الهدف/المستخدم:** إنشاء/تحقق/إلغاء (owner/manager/accountant/sales؛ تحديث/تحقق/إلغاء owner/manager/accountant).
- **الاستخدام:** حساب tax/total → `INV-...` → `insert_returning_id` → draft→validated/cancelled.
- **المدخلات/النتائج:** `InvoiceCreate/Update` → `Invoice`/`IdResponse`.
- **API/Backend/DB:** `/api/v1/invoices/*` (`invoice.py:20-85`) — `invoice.py:12-159` (F-019/F-020) — `invoices`.
- **الحالة:** Implemented / Registered API / No Special Config / Integration Test Covered.

## المجال 4: الجمارك

### FN-006 أكواد HS وحساب الرسوم
- **الهدف/المستخدم:** بحث HS وحساب duty/tax (`get_current_user`).
- **الاستخدام:** بحث → `duty`/`tax`.
- **المدخلات/النتائج:** `DutyCalculationRequest` → dict.
- **API/Backend/DB:** `/api/v1/customs/hs-codes`,`/calculate-duties` (`customs.py:47-76`) — `customs.py:32-85` (F-021/F-022) — `hs_codes`.
- **الحالة:** Implemented / Registered API / No Special Config / Integration Test Covered.

### FN-007 التصريحات الجمركية
- **الهدف/المستخدم:** إنشاء/تقديم تصريح (owner/manager/logistics).
- **الاستخدام:** `CD-...` → draft → submit.
- **المدخلات/النتائج:** `CustomsDeclarationCreate/Update` → dict.
- **API/Backend/DB:** `/api/v1/customs/declarations` و`/submit` (`customs.py:79-125`) — `customs.py:88-178` (F-022) — `customs_declarations`.
- **الحالة:** Implemented / Registered API / No Special Config / Integration Test Covered.

## المجال 5: الشحن

### FN-008 الأسعار والحجز والملصقات
- **الهدف/المستخدم:** مقارنة أسعار/حجز/ملصق (`get_current_user`؛ حجز owner/manager/sales/logistics).
- **الاستخدام:** `_init_providers` → `fetch_rates` → `create_shipment` → `_insert_shipping_label` → `get_label`.
- **المدخلات/النتائج:** `RateRequest`,`CreateShipmentRequest`,`ShipmentCreate`.
- **API/Backend/DB:** `/api/v1/shipping/{rates,shipments,label}` (`shipping.py:41-110`) — `shipping/__init__.py:124-496,999-1107` (F-017/F-018) — `shipments`,`shipping_labels`,`shipping_providers`,`shipping_logs`.
- **التكاملات:** LetMeShip/SendCloud، notification، credentials.
- **الحالة:** Implemented / Registered API / Persistent Storage Required / Integration Test Covered.

### FN-009 التتبع والإلغاء والتسليم
- **الهدف/المستخدم:** تتبع/إلغاء/تسليم (`get_current_user`؛ owner/manager/logistics).
- **الاستخدام:** `track_shipment` → `cancel_shipment` → `record_delivery_confirmation`.
- **المدخلات/النتائج:** `ShipmentUpdate`,`DeliveryConfirmationRequest`.
- **API/Backend/DB:** `/api/v1/shipping/track/{id}`,`/cancel`,`/delivery/confirm`,`/history` (`shipping.py:70-221`) — `shipping/__init__.py:501-638,1113-1221` (F-018).
- **الحالة:** Implemented / Registered API / No Special Config / Integration Test Covered.

### FN-010 المزودون وقوالب الطرود
- **الهدف/المستخدم:** CRUD مزودين/قوالب + اختبار اتصال.
- **المدخلات/النتائج:** `ShippingProvider*`,`ParcelTemplate*`.
- **API/Backend/DB:** `/api/v1/shipping/providers*`,`/parcel-templates*` (`shipping.py:115-181`) — `shipping/__init__.py:643-824` (F-018).
- **الحالة:** Implemented / Registered API / External Credentials Required / Integration Test Covered.

## المجال 6: المستندات والموارد

### FN-011 المستندات
- **الهدف/المستخدم:** رفع/إدارة (قراءة/رفع؛ حذف owner/manager).
- **الاستخدام:** فحص PDF/JPG/PNG ≤10MB → يخزن الاسم/المسار → CRUD.
- **API/Backend/DB:** `/api/v1/documents/*` (`documents.py:19-82`) — `document.py:10-156` (F-023/F-024) — `documents`.
- **الحالة:** Implemented / Registered API / Persistent Storage Required / Integration Test Covered.

### FN-012 الموارد
- **الهدف/المستخدم:** مكتبة موارد (قراءة؛ إنشاء/تعديل owner/manager/admin_staff؛ حذف owner/manager).
- **الاستخدام:** `_validate_url` → `is_active=1` → الحذف تعطيل.
- **API/Backend/DB:** `/api/v1/resources/*` (`resources.py:19-80`, F-097) — `services/resource.py:11-162` (بلا مدخل F تفصيلي؛ مُدرج في 4.2/4.3) — `resources`.
- **الحالة:** Implemented / Registered API / No Special Config / Integration Test Covered.

## المجال 7: التصدير

### FN-013 سير عمل التصدير (Export Workflow)
- **الهدف/المستخدم:** تتبع draft→completed (owner/manager/logistics؛ قراءة admin_staff).
- **الاستخدام:** `EW-...` → `transition_workflow` + `validate_workflow_readiness` → customs/shipping.
- **API/Backend/DB:** `/api/v1/export-workflows/*` (`workflow.py:28-111`) — `workflow.py:12-461` (F-098/F-133) + `workflow_validation.py` (F-134) — `export_workflows`,`export_workflow_items`.
- **الحالة:** Implemented / Registered API / No Special Config / Integration Test Covered.

### FN-014 جاهزية التصدير
- **الهدف/المستخدم:** تقرير جاهزية + توصية (`get_current_user`).
- **الاستخدام:** 4 أقسام عبر KnowledgeOrchestrator + World Bank → checklist.
- **API/Backend/DB:** `POST /api/v1/export-readiness/analyze` (`export_readiness.py:29-45`) — `export_readiness.py:38-464` (F-094/F-128) — لا DB مباشر.
- **الحالة:** Implemented / Registered API / External Credentials Required / Static Analysis Only.

## المجال 8: البحث والبيانات

### FN-015 البحث
- **الهدف/المستخدم:** بحث 9 كيانات (`require_role`).
- **API/Backend/DB:** `GET /api/v1/search` (`search.py:11`) — `search.py:178-200` (F-033/F-034).
- **الحالة:** Implemented / Registered API / No Special Config / Integration Test Covered.

### FN-016 اكتشاف المصادر
- **الهدف:** اختيار مصادر مؤهّلة (داخل Research). **المدخلات/النتائج:** `DiscoveryRequest`→`DiscoveryResult`.
- **Backend/DB:** `research/sources/discovery.py:15-73` (F-086) — لا DB.
- **الحالة:** Implemented / Internal Only / No Special Config / Static Analysis Only.

### FN-017 Research Orchestrator
- **الهدف/المستخدم:** خط 7 مراحل (`POST /api/v1/research/requests`).
- **Backend/DB:** `research/orchestrator.py:396-417` (F-069) — `_in_memory_store` (`routers/research.py:202-272`).
- **الحالة:** Implemented / Registered API / No Special Config / Static Analysis Only.

### FN-018 Trade Intelligence
- **الهدف/المستخدم:** تحليل موردين/مشترين/اتجاهات/مقارنة/تقارير (`/api/v1/trade-intelligence/*`).
- **Backend/DB:** `trade_intelligence.py:122-294` (F-035/F-036) — DB مباشر + memory.
- **الحالة:** Implemented / Registered API / No Special Config / Integration Test Covered.

### FN-019 Business Intelligence
- **الهدف:** توليد إجابة BI (داخل DEM missions). **Backend:** `synthesizer.py:21-140` (F-330) — لا DB.
- **الحالة:** Implemented / Internal Only / No Special Config / Static Analysis Only.

### FN-020 Knowledge Graph
- **الهدف/المستخدم:** nodes/edges/traverse/sync (`/api/v1/knowledge-graph/*`).
- **Backend/DB:** `knowledge_graph.py:345-532` (F-029/F-030) — `knowledge_nodes`,`knowledge_edges`.
- **الحالة:** Implemented / Registered API / No Special Config / Integration Test Covered.

### FN-021 مصادر التجارة الدولية
- **الهدف:** World Bank/UNComtrade/FAOSTAT/GCCStat (عبر Research).
- **Backend:** `uncomtrade_provider.py:44-88` (F-302)، `worldbank_lpi_provider.py:43-114` (F-304)، `faostat_provider.py:48-134` (F-289)، `gccstat_provider.py:47-131` (F-291).
- **الحالة:** Implemented / Internal Only / External Credentials Required / Static Analysis Only.

## المجال 9: الذكاء والأتمتة

### FN-022 Agent/Planner/Executor
- **الهدف:** تحويل نية إلى خطة وتنفيذ أدوات. **Backend:** `core/orchestrator.py:33` (F-332)، `core/planner.py:47` (F-333)، `execution_engine/orchestrator.py:59` (F-338).
- **الحالة:** Implemented / Internal Only / No Special Config / Static Analysis Only.

### FN-023 Missions/Goals/Workflows
- **الهدف:** تجزئة أهداف إلى خطط/مهام. **Backend:** `mission_planner/planner.py:24` (F-397)، `plan/planner.py:38` (F-372)، `goal/manager.py:58` (F-342).
- **الحالة:** Implemented / Internal Only / No Special Config / Static Analysis Only.

### FN-025 Approval/Decision Engine
- **الهدف:** اختيار مسار/موافقة. **Backend:** `decision_engine/engine.py:117` (F-335)، `approval/gate.py:23` (F-311)، `approval/resume.py:13` (F-312).
- **الحالة:** Implemented / Internal Only / No Special Config / Static Analysis Only.

### FN-026 ETA
- **الهدف/المستخدم:** امتثال ETA (`/api/v1/eta/*`).
- **Backend/DB:** `routers/eta.py:26` (F-093) — ETA connectors/logs.
- **الحالة:** Implemented / Registered API / External Credentials Required / Static Analysis Only.

### FN-036 الإشعارات
- **الهدف/المستخدم:** إرسال بريد (`POST /api/v1/notifications/send`).
- **Backend/DB:** `notification.py:156` (F-032) — `notification_*`.
- **الحالة:** Implemented / Registered API / External Credentials Required / Static Analysis Only.

### FN-028 Audit
- **الهدف:** تسجيل الأحداث (`GET /api/v1/audit/logs`).
- **Backend/DB:** `audit/recorder.py:8` (F-314)، `services/audit.py:12` (F-026) — `agent_audit_logs`,`audit_logs`.
- **الحالة:** Implemented / Registered API / No Special Config / Integration Test Covered.

### FN-029 Avatar WebSocket
- **الهدف/المستخدم:** قناة Avatar (`WS /ws/avatar`).
- **Backend/DB:** `avatar_ws.py:442` (F-402) — `agent_sessions`.
- **الحالة:** Implemented / Registered API / No Special Config / Static Analysis Only.

### FN-030 المهام المجدولة
- **الهدف:** ETA/Shipping دوري. **Backend:** `eta_scheduler.py:34` (F-063)، `shipping_scheduler.py:34` (F-064).
- **الحالة:** Implemented / Internal Only / No Special Config / Static Analysis Only.

### FN-033 مدير التصدير الرقمي (DEM)
- **الهدف/المستخدم:** جلسات/مهام/موافقات (`/api/v1/digital-export-manager/*`).
- **Backend/DB:** `digital_export_manager.py:198-1125` (F-092) — `agent_*`,`export_workflows`.
- **الحالة:** Implemented / Registered API / External Credentials Required / Static Analysis Only.

## المجال 10: الخدمات المشتركة

### FN-027 Auth/Roles
- **الهدف/المستخدم:** JWT + RBAC (`/api/v1/auth/*`, `/users/*`, `/roles/*`).
- **Backend/DB:** `auth.py:17` (F-007)، `users.py:12` (F-011)، `roles.py:9` (F-012) — `users`,`roles`,`token_blacklist`.
- **الحالة:** Implemented / Registered API / No Special Config / Integration Test Covered.

### FN-031 طبقة البيانات
- **الهدف:** اتصال/مخطط/ترحيل. **Backend:** `database.py:22-53,172-179` (F-003) — كل الجداول.
- **الحالة:** Implemented / Internal Only / No Special Config / Static Analysis Only.

### FN-032 العملاء المحتملون
- **الهدف/المستخدم:** سرد/قراءة Excel من Drive (`/api/v1/potential-customers/*`).
- **Backend:** `potential_customers.py:14-249` (F-095) — Google Drive/openpyxl.
- **الحالة:** Implemented / Registered API / External Credentials Required / Static Analysis Only.

### FN-038 لوحة التحكم (Dashboard)
- **الهدف/المستخدم:** إحصاءات/خط زمني (`GET /api/v1/dashboard`).
- **Backend:** `dashboard.py:10` (F-027) — `dashboard.py:5-93` (F-028).
- **الحالة:** Implemented / Registered API / No Special Config / Integration Test Covered.

### FN-039 نموذج الاتصال (Contact)
- **الهدف/المستخدم:** إرسال رسالة (`POST /contact`).
- **Backend:** `contact.py:18` (F-091) — logger.
- **الحالة:** Implemented / Registered API / No Special Config / Static Analysis Only.

### FN-040 مستكشف البنية (Architecture Explorer)
- **الهدف/المستخدم:** استكشاف graph (`/api/v1/architecture-explorer/*`).
- **Backend:** `architecture_explorer.py:19` (F-090) — `engine.py` (F-051)، `loader.py` (F-054)، `models.py` (F-055)، `integration.py` (F-053).
- **الحالة:** Implemented / Registered API / No Special Config / Integration Test Covered.

---

## Internal Backend Capabilities (18 عنصرًا = 12 مستقلة + 5 فرعية + 1 متداخل)

### 12 Independent Capabilities
| القدرة | الدور | الوظائف الداعمة | الملفات | F | التسجيل/الربط |
|---|---|---|---|---|
| LLM | استدلال | FN-014/022/033 | `agent/llm/provider.py:46` | F-308 | Internal |
| Memory | ذاكرة مؤسسية | FN-022/023/033 | `agent/memory/sqlite_provider.py:90` | F-348 | Internal |
| Knowledge | مزج معرفة | FN-014/017/021 | `agent/knowledge/orchestrator.py:43` | F-295 | Internal |
| Autonomy | إنفاذ الاستقلالية | FN-022 | `agent/autonomy/*` | F-315..320 | Internal |
| Decision Engine | اختيار مسار | FN-025 | `decision_engine/engine.py:117` | F-335 | Internal |
| Mission Orchestration | تنفيذ مهام | FN-023/033 | `mission_planner/planner.py:24` | F-397 | Internal |
| Credentials | إدارة أسرار المزودين | FN-008/010/026 | `core/credentials/*` | F-056..062 | Internal |
| Training | وضع التدريب | FN-022 | `agent/training/service.py` | F-048 | Internal |
| Audit | تسجيل | FN-028 | `agent/audit/recorder.py:8` | F-314 | Registered (FN-028) |
| Monitoring | مراقبة | FN-037 | `monitoring/service.py:60` | F-399 | Internal |
| Agent Router | جلسات/تنفيذ/أدوات | — | `routers/agent.py:15` | F-089 | **Not Wired** (كود فعلي، غير مسجّل) |
| Insights | توليد رؤى | FN-022/023 | `agent/insights/*` | F-280..284 | Internal |

### 5 Sub-capabilities (لا تُحتسب مستقلة)
| العنصر | القدرة الأم | F | الملفات |
|---|---|---|---|
| Goal Evolution | Mission Orchestration | F-345 | `goal_evolution.py` |
| Execution Planning | Mission Orchestration | F-340 | `execution_planner/planner.py` |
| Multi-Mission | Mission Orchestration | F-400 | `multi_mission_orchestrator.py` |
| Outcome | Mission Orchestration | F-401 | `outcome.py` |
| Response Builder | Avatar WS (FN-029) | F-377 | `response/builder.py` |

### 1 Overlap / Duplicate (لا يُحتسب قدرة إضافية)
| العنصر | المرجع | الملفات | السبب |
|---|---|---|---|
| Architecture Explorer | F-050..055 | `architecture_explorer/*` | نفس مكوّن وظيفة المستخدم FN-040؛ مكوّن داعم/متداخل، لا قدرة مستقلة إضافية |

## سجل دمج/تقسيم المعرفات
- FN-024 → **Internal Capability (LLM)**؛ FN-034 Memory، FN-035 Knowledge (split internal).
- FN-026 → User (ETA)؛ FN-036 User (Notifications) (split).
- FN-028 → User (Audit)؛ FN-037 **Internal Capability (Monitoring)** (split).
- FN-033 DEM User (لا دمج مع FN-013).
- FN-038/039/040 User (مضافة).
- لا حذف/إعادة ترقيم؛ 0 تاريخي/مدمج.
- تصنيف القدرات: 12 مستقلة + 5 فرعية + 1 متداخل = 18 عنصرًا.

## مصفوفة التتبع (Traceability) — كل FN مرة واحدة
| FN | التصنيف | المجال/القدرة | API | F |
|---|---|---|---|---|
| 001 | User | الموردون | suppliers | F-013/014 |
| 002 | User | الموردون | suppliers | F-014 |
| 003 | User | العملاء | customers | F-015/016 |
| 004 | User | العملاء | customers | F-016 |
| 005 | User | الفواتير | invoices | F-019/020 |
| 006 | User | الجمارك | customs | F-021/022 |
| 007 | User | الجمارك | customs | F-022 |
| 008 | User | الشحن | shipping | F-017/018 |
| 009 | User | الشحن | shipping | F-018 |
| 010 | User | الشحن | shipping | F-018 |
| 011 | User | المستندات | documents | F-023/024 |
| 012 | User | الموارد | resources | F-097 |
| 013 | User | التصدير | export-workflows | F-098/133/134 |
| 014 | User | التصدير | export-readiness | F-094/128 |
| 015 | User | البحث | search | F-033/034 |
| 016 | User | البحث | — | F-086 |
| 017 | User | البحث | research | F-069 |
| 018 | User | البحث | trade-intelligence | F-035/036 |
| 019 | User | البحث | — | F-330 |
| 020 | User | البحث | knowledge-graph | F-029/030 |
| 021 | User | البحث | — | F-302/304/289/291 |
| 022 | User | الذكاء | — | F-332/333/338 |
| 023 | User | الذكاء | — | F-397/372/342 |
| 024 | Internal | LLM | — | F-308 |
| 025 | User | الذكاء | — | F-335/311/312 |
| 026 | User | الذكاء | eta | F-093 |
| 027 | User | مشترك | auth/users/roles | F-007/011/012 |
| 028 | User | الذكاء | audit | F-314/026 |
| 029 | User | الذكاء | WS avatar | F-402 |
| 030 | User | الذكاء | — | F-063/064 |
| 031 | User | مشترك | — | F-003 |
| 032 | User | مشترك | potential-customers | F-095 |
| 033 | User | الذكاء | digital-export-manager | F-092 |
| 034 | Internal | Memory | — | F-348 |
| 035 | Internal | Knowledge | — | F-295 |
| 036 | User | الذكاء | notifications | F-032 |
| 037 | Internal | Monitoring | — | F-399 |
| 038 | User | مشترك | dashboard | F-027/028 |
| 039 | User | مشترك | contact | F-091 |
| 040 | User | مشترك | architecture-explorer | F-090 |

## الفجوات والأسئلة
- `init_db` SQLite-only (guard `database.py:175-179`)؛ ليس خلل PG.
- `sqlite_provider.py:100-101` فشل تهيئة صامت — خطر توافق محتمل.
- `auth.py:180` `.get` نتيجة تحليل ساكن (Refresh) — غير مثبت تشغيليًا.
- `add_workflow_item` غير مثبتة (Mock فقط).
- labels/APScheduler/WebSocket متطلبات نشر.
- `agent.router` غير مسجّل؛ لا واجهة متاحة.
- أسئلة: تسجيل agent.router، تشغيل PG فعلي للذاكرة/WS، قرار الاستضافة، Object Storage/Worker.

## ملاحظات
- لا Endpoint = شاشة Frontend؛ لا يُفترض وجود واجهة.
- Mock Tests ليست دليل تشغيل.