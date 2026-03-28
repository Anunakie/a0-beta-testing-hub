# 🧪 Beta Testing Hub

A community board for Agent Zero users to discover apps seeking beta testers and list their own projects for testing.

## Features

- **Browse Apps** — Grid of apps seeking testers, filterable by category and platform
- **Sign Up to Test** — One click to sign up and open the beta URL
- **List Your App** — Submit your own app with description, platform, category, and signup link
- **Tester Progress** — Visual progress bar showing testers signed up vs needed
- **Pre-seeded** — SynchroSoul (synchrosoul.app) listed as the first app

## How to Use

### Find Apps to Test
1. Click the **🧪 Beta Hub** button in the Agent Zero sidebar
2. Browse the app listings
3. Filter by category or platform if needed
4. Click **🧪 Sign Up to Test** to register as a tester and be taken to the signup page

### List Your App
1. Click the **🧪 Beta Hub** button in the sidebar
2. Switch to the **➕ List Your App** tab
3. Fill in your app details including a beta signup URL
4. Click **🚀 List My App**

## Storage

Listings are stored in `data/listings.json` within the plugin directory. This file persists across Agent Zero restarts.

## API Endpoints

All endpoints are accessible via `POST /api/plugin/beta_testing_hub/BetaHubListings`:

| Action | Description |
|--------|-------------|
| `list` | Get all active listings (optional `category`, `platform` filters) |
| `create` | Create a new listing |
| `signup` | Increment tester count for a listing |
| `delete` | Soft-delete a listing |

## Contributing

This plugin is open source. To contribute improvements, fork the Agent Zero repository and submit a pull request.

## About SynchroSoul

The first app listed in the Beta Hub is [SynchroSoul](https://synchrosoul.app) — a spiritual wellness PWA featuring angel number logging, soul sync matching, AI Oracle readings, numerology blueprints, dream journals, and more.

- **Beta signup**: https://synchrosoul.app/beta
- **Platform**: Web PWA + Android (Google Play)
- **Category**: Spiritual / Wellness
