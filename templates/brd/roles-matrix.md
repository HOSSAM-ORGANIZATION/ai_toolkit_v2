# Roles, Permissions & Guest Access Matrix Template

> **Purpose:** Formalizes the Role-Based Access Control (RBAC) hierarchy and defines strict boundaries for unauthenticated (Guest) browsing vs authenticated capabilities.  
> **Synergy:** Directly dictates when and where `templates/blueprints/patterns/guest_guard.dart.template` is triggered in the Flutter UI.

---

## 1. Actor Hierarchy & Definitions

| Role Slug | Display Name | Authentication Requirement | Onboarding / Verification State |
| :--- | :--- | :--- | :--- |
| `guest` | Unauthenticated Visitor | None | Anonymous session |
| `customer` | Registered Customer | Verified Mobile Phone (OTP) | Active / Verified |
| `provider` | Service Provider / Store | Business Credentials + KYC | `pending_approval` \| `active` \| `suspended` |
| `courier` | Delivery Courier | ID + Driving License KYC | `pending_approval` \| `active` \| `suspended` |
| `admin` | Platform Operator | Two-Factor Auth (2FA) | Super Admin \| Operations \| Support |

---

## 2. Feature Access & Guest Guard Matrix

| Feature / Action | Guest | Customer | Provider | Courier | Admin | Auth Action / Guard Behavior |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Browse Home & Products | ✅ Allowed | ✅ Allowed | ❌ N/A | ❌ N/A | ❌ N/A | Public view |
| Search & Filter | ✅ Allowed | ✅ Allowed | ❌ N/A | ❌ N/A | ❌ N/A | Public view |
| Add to Cart | ✅ Allowed | ✅ Allowed | ❌ N/A | ❌ N/A | ❌ N/A | Local cache allowed |
| Proceed to Checkout | 🔒 Guarded | ✅ Allowed | ❌ N/A | ❌ N/A | ❌ N/A | Triggers `GuestGuardModal` → Auth Login |
| Add to Favorites | 🔒 Guarded | ✅ Allowed | ❌ N/A | ❌ N/A | ❌ N/A | Triggers `GuestGuardModal` → Auth Login |
| Track Live Order | ❌ Blocked | ✅ Allowed | ❌ N/A | ✅ Allowed | ✅ Allowed | Requires active order token |
| Manage Store Catalog | ❌ Blocked | ❌ Blocked | ✅ Allowed | ❌ N/A | ✅ Allowed | Requires Provider KYC `active` |
| Accept Delivery Task | ❌ Blocked | ❌ Blocked | ❌ N/A | ✅ Allowed | ✅ Allowed | Requires Courier KYC `active` |

---

## 3. Guest Guard Protocol

1. **Read-Only / Exploration:** Guests can freely view public content without encountering aggressive login popups.
2. **Action Gate:** When a guest attempts a stateful or transactional action (Checkout, Favorite, Chat, Review), the application intercepts the tap with a `GuestGuard` bottom sheet.
3. **Session Resumption:** After successful login/OTP verification, the app must automatically resume the intended action without forcing the user to re-navigate.
