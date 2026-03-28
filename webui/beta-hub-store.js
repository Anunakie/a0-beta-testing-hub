// Beta Testing Hub Alpine Store
import { createStore } from "/js/AlpineStore.js";
import { toastFrontendError, toastFrontendSuccess } from "/components/notifications/notification-store.js";

const API = "/api/plugin/beta_testing_hub/BetaHubListings";

async function apiCall(payload) {
  const res = await fetch(API, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

export const store = createStore("betaHubStore", {
  // State
  tab: "browse",           // 'browse' | 'submit'
  listings: [],
  loading: false,
  filterCategory: "",
  filterPlatform: "",
  signedUp: {},            // listing_id -> true (track signups per session)

  // Submit form fields
  form: {
    name: "",
    tagline: "",
    description: "",
    category: "Productivity",
    platforms: [],
    beta_url: "",
    app_url: "",
    developer: "",
    testers_needed: 10,
    tags: "",
    icon: "🚀",
  },
  submitting: false,

  init() {},

  async onOpen() {
    await this.loadListings();
  },

  cleanup() {
    this.tab = "browse";
    this.filterCategory = "";
    this.filterPlatform = "";
  },

  async loadListings() {
    this.loading = true;
    try {
      const data = await apiCall({
        action: "list",
        category: this.filterCategory,
        platform: this.filterPlatform,
      });
      if (data.success) {
        this.listings = data.listings || [];
      } else {
        toastFrontendError(data.error || "Failed to load listings.", "Beta Hub");
      }
    } catch (e) {
      toastFrontendError("Network error loading listings.", "Beta Hub");
    } finally {
      this.loading = false;
    }
  },

  async applyFilters() {
    await this.loadListings();
  },

  async signUp(listing) {
    if (this.signedUp[listing.id]) return;
    try {
      const data = await apiCall({ action: "signup", listing_id: listing.id });
      if (data.success) {
        this.signedUp[listing.id] = true;
        // Increment locally for instant feedback
        const idx = this.listings.findIndex(l => l.id === listing.id);
        if (idx !== -1) this.listings[idx].testers_signed = (this.listings[idx].testers_signed || 0) + 1;
        toastFrontendSuccess(`Signed up to test ${listing.name}!`, "Beta Hub");
        // Open the beta URL in a new tab
        if (listing.beta_url) window.open(listing.beta_url, "_blank");
      } else {
        toastFrontendError(data.error || "Signup failed.", "Beta Hub");
      }
    } catch (e) {
      toastFrontendError("Network error during signup.", "Beta Hub");
    }
  },

  async submitListing() {
    if (!this.form.name.trim()) {
      toastFrontendError("App name is required.", "Beta Hub"); return;
    }
    if (!this.form.beta_url.trim()) {
      toastFrontendError("Beta signup URL is required.", "Beta Hub"); return;
    }
    this.submitting = true;
    try {
      const data = await apiCall({
        action: "create",
        name: this.form.name,
        tagline: this.form.tagline,
        description: this.form.description,
        category: this.form.category,
        platform: this.form.platforms,
        beta_url: this.form.beta_url,
        app_url: this.form.app_url,
        developer: this.form.developer,
        testers_needed: this.form.testers_needed,
        tags: this.form.tags,
        icon: this.form.icon,
      });
      if (data.success) {
        toastFrontendSuccess(`"${this.form.name}" listed successfully!`, "Beta Hub");
        this.resetForm();
        this.tab = "browse";
        await this.loadListings();
      } else {
        toastFrontendError(data.error || "Failed to submit listing.", "Beta Hub");
      }
    } catch (e) {
      toastFrontendError("Network error submitting listing.", "Beta Hub");
    } finally {
      this.submitting = false;
    }
  },

  resetForm() {
    this.form = {
      name: "", tagline: "", description: "",
      category: "Productivity", platforms: [],
      beta_url: "", app_url: "",
      developer: "", testers_needed: 10,
      tags: "", icon: "🚀",
    };
  },

  togglePlatform(platform) {
    const idx = this.form.platforms.indexOf(platform);
    if (idx === -1) this.form.platforms.push(platform);
    else this.form.platforms.splice(idx, 1);
  },

  hasPlatform(platform) {
    return this.form.platforms.includes(platform);
  },

  progressPercent(listing) {
    if (!listing.testers_needed) return 0;
    return Math.min(100, Math.round((listing.testers_signed / listing.testers_needed) * 100));
  },

  categories: [
    "All", "Productivity", "Spiritual / Wellness", "Social",
    "Entertainment", "Finance", "Health", "Education",
    "Developer Tools", "Games", "Other"
  ],

  platforms: ["Web PWA", "Android", "iOS", "Windows", "Mac", "Linux"],
});
