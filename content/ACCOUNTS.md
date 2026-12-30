# Paskle accounts: setup

Accounts are optional. Everyone can study as a guest; signing in saves progress to the account
and keeps it in step between the website and the Android app. People sign in with a 6-digit code
sent by email, or with Google. There are no passwords.

The code is already in the app, switched off. Do the steps below once, then switch it on.

## 1. Create the Supabase project

1. Go to supabase.com, sign in, and click **New project**.
   - Name: `paskle`
   - Region: **East US (North Virginia)**. The privacy policy says data is stored in the United States.
   - Save the database password somewhere safe. The app never needs it.
2. Open **SQL Editor → New query**, paste all of `supabase/schema.sql`, and click **Run**.
   This creates the `progress` table, its privacy rules and the `delete_my_account` function.
3. Open **Project Settings → API** and copy:
   - the **Project URL** (`https://xxxx.supabase.co`)
   - the **publishable key** (called `anon` `public` in older projects).
   Both are meant to be public. Never put the `service_role` / secret key in the app.

## 2. Email sign-in codes

1. **Authentication → Sign In / Providers → Email**: Email turned on.
   "Confirm email" can stay on; the code confirms the address.
2. **Authentication → Emails → Templates**: in both **Magic Link** and **Confirm signup**,
   replace the body with a code instead of a link, for example:

   ```html
   <h2>Your Paskle sign-in code</h2>
   <p>Enter this code in Paskle to sign in:</p>
   <p style="font-size:28px;font-weight:bold;letter-spacing:4px">{{ .Token }}</p>
   <p>It expires in 1 hour. If you didn't ask for it, you can ignore this email.</p>
   ```
   Subject: `Your Paskle sign-in code`.
3. **Send emails through Resend** (Supabase's built-in sender is limited to a few emails an hour
   and is for testing only):
   - In Resend, add the domain `paskleapp.com` and add the DNS records it shows in Hostinger
     (hPanel → Domains → DNS). Wait until Resend shows the domain as verified.
   - Create an API key in Resend (Sending access).
   - In Supabase, **Authentication → Emails → SMTP Settings**: turn on custom SMTP.
     Host `smtp.resend.com`, port `465`, username `resend`, password = the Resend API key,
     sender email `noreply@paskleapp.com`, sender name `Paskle`.
   - **Authentication → Rate Limits**: raise "emails sent per hour" (for example to 100).

## 3. Google sign-in

1. In Google Cloud Console (console.cloud.google.com), create or pick a project.
2. **Google Auth Platform → Branding**: app name Paskle, support email, logo optional,
   home page `https://paskleapp.com`, privacy policy `https://paskleapp.com/privacy.html`,
   terms `https://paskleapp.com/terms.html`, authorized domain `paskleapp.com`
   (and your `xxxx.supabase.co` domain if it asks). Audience: External. Publish the app.
3. **Clients → Create client → Web application**:
   - Authorized JavaScript origins: `https://paskleapp.com`
   - Authorized redirect URIs: `https://xxxx.supabase.co/auth/v1/callback` (your project URL + `/auth/v1/callback`)
   Copy the Client ID and Client secret.
4. In Supabase, **Authentication → Sign In / Providers → Google**: turn it on and paste the
   Client ID and secret.

## 4. Where sign-in may send people back

Supabase, **Authentication → URL Configuration**:
- Site URL: `https://paskleapp.com`
- Redirect URLs (add each):
  - `https://paskleapp.com/**`
  - `app.lexcellent.paskle://auth` (the Android app)
  - `http://localhost:8000/**` (only if you test on your computer)

## 5. Switch accounts on

In `config.js` (shared by the app and the website):

```js
window.PASKLE_CONFIG = {
  supabaseUrl: "https://xxxx.supabase.co",
  supabaseKey: "your publishable key"
};
```

and in `app.html`: `const CONFIG={payments:false,accounts:true, ...};`

Bump `VERSION` in `sw.js`, commit and push. The website updates by itself. For the Android app,
run `npm install` once in `android-app/` (it adds the Browser plugin used for Google sign-in),
then `npm run sync`, and build a new release.

## 6. Google Play

- **App content → Data safety**: the app now collects, when someone creates an account:
  email address, name (Google sign-in), user IDs, and app activity / in-app actions (progress).
  Purpose: account management and app functionality. Encrypted in transit: yes.
  Users can request deletion: yes. Collection is optional (accounts are optional).
- **Account deletion URL**: `https://paskleapp.com/delete-account.html`
- **Sign in details** (app access): every part of the app works without signing in, so
  "No part of my app is restricted" stays correct. If that ever changes (for example paid
  content that needs an account), give reviewers a test account there.

## How it works (for later changes)

- `vendor/supabase.js` is the Supabase JavaScript library (v2.121.0, MIT), loaded only when
  accounts are on and configured.
- `Acct` in `app.html` handles sign-in, sign-out and deletion. `Sync` keeps one row per
  account in `progress`: on sign-in it merges guest progress with the account (each answer keeps
  the copy answered more times, each word the newest, and settings come from the device that
  changed something last), then saves changes a few seconds after they happen.
- Signing out leaves progress on the device. Deleting the account removes the account and its
  progress row on the server (`delete_my_account`), and keeps the device's progress as a guest.
- With `accounts:true` and `config.js` empty, sign-in runs in demo mode on the device only, which
  is useful for testing screens.
