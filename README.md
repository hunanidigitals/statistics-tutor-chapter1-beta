# Statistics Tutor — Chapter 1 beta

Mobile-friendly beta for regression and correlation. The public Vercel URL is protected by HTTP Basic Authentication, and the solver API checks the same credentials. The Python functions use only the standard library.

## Tester access

- Open the Vercel URL in Chrome.
- When prompted, enter the username and password configured in Vercel.
- Try a solver or scatter diagram.
- Tap **Send feedback on WhatsApp** to send a prepared message to Hunani Digitals. The tester chooses whether to send it.

## Vercel setup

This project is designed for the private repository `hunanidigitals/statistics-tutor-chapter1-beta` and Vercel's Python Functions runtime.

1. Connect the private GitHub repository to the Vercel project. Keep the repository private.
2. In Vercel **Project Settings → Environment Variables**, add the login values for Production and Preview. The code reads the existing keys `Username` and `Password`; it also accepts `BETA_USERNAME` and `BETA_PASSWORD`.
3. Deploy the project. Vercel should request HTTP Basic credentials when opening the site. The API at `/api/solve` checks the same credentials.
4. After changing the environment variables, redeploy so the new values are applied.

The page HTML is served by the protected Python function rather than as a root-level static file. Do not add a public root `index.html`, because Vercel serves files before applying rewrites.

## Privacy and beta limits

- No textbook pages, copied book questions, or exercise text are included.
- The app does not save student inputs or feedback.
- Passwords are read from Vercel's environment settings, not stored in GitHub.
- This is a shared beta login, not a separate account for each tester. Use a temporary beta password and change it after the testing round.
- Vercel currently labels its Python Functions runtime as Beta. See [Python Functions](https://vercel.com/docs/functions/runtimes/python) and [environment variables](https://vercel.com/docs/environment-variables).
