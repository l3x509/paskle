/* Paskle settings shared by the app (app.html) and the website pages.
   Supabase project (Project Settings > API): the URL and the publishable key are meant to be public;
   the rules in supabase/schema.sql keep everyone's data private. Leave both empty until the project exists.
   Filling them in turns on the anonymous daily counts; sign-in also needs CONFIG.accounts in app.html.
   See content/ACCOUNTS.md and content/COUNTS.md. */
window.PASKLE_CONFIG = {
  supabaseUrl: "",
  supabaseKey: ""
};
