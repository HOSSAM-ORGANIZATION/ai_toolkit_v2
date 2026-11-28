# Canonical Domain Glossary Template

> **Language Protocol:** Source terms (Arabic) are mapped to immutable English canonical slugs.  
> **Mandatory Rule:** All agents, file names, API payloads, domain classes, and UI routes must consume the **Canonical Slug**. Never use aliases or arbitrary translations.

---

## 1. Domain Terminology Map

| Source Term (Arabic) | Canonical Slug (English) | Forbidden Aliases | Category | Context & Business Definition |
| :--- | :--- | :--- | :--- | :--- |
| `مزود الخدمة` / `التاجر` | `provider` | vendor, merchant, seller | Actor | The licensed commercial entity offering products/services. |
| `العميل` / `المستخدم` | `customer` | user, client, buyer | Actor | End consumer ordering through the mobile app. |
| `مندوب التوصيل` | `courier` | delivery, driver, captain | Actor | Delivery personnel fulfilling logistics. |
| `الطلب` | `order` | request, cart_item | Entity | The formal transactional agreement between customer and provider. |
| `الحجز المجدول` | `scheduled_reservation` | booking, appointment | Entity | Advance calendar reservation for on-site services. |

---

## 2. Naming & Style Conventions

1. **Slugs:** Lowercase snake_case (`order_details`, `provider_profile`).
2. **Singular vs Plural:** Entities are named in singular form (`product`, `category`). Collections and lists use plural (`products`, `categories`).
3. **Immutability:** Do not change a canonical slug mid-project. If a term must be updated, execute a global refactor across `ai_specs/brd/`, `ai_specs/design/`, and code tokens.
4. **Localization Alignment:** User-facing Arabic strings are managed in ARB localization files; code identifiers always follow the canonical English slug.
