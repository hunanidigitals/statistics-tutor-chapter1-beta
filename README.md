# Statistics Tutor — Chapter 1 beta

Mobile-friendly private beta for regression and correlation. It includes seven numerical calculations, a scatter diagram from paired X/Y values, input validation, and a WhatsApp feedback button. The app uses Python's standard library only.

## What testers do

1. Open the service link in Chrome on a phone.
2. Enter username `student` and the password you share with them.
3. Try a solver or scatter diagram.
4. Tap **Send feedback on WhatsApp** to send a prepared message to Hunani Digitals. The tester can edit it and chooses whether to send it.

## Set up GitHub and Render

This folder is its own Git repository. Connect it to a new private GitHub repository, then connect that repository to Render.

1. Create a **private** GitHub repository named `statistics-tutor-chapter1-beta`. Keep it empty (do not add a README, license, or `.gitignore` on GitHub).
2. Open Git CMD or PowerShell in this folder. Run the following, replacing `<your-github-username>` with the account that owns the new repository:

   ```text
   git remote add origin https://github.com/<your-github-username>/statistics-tutor-chapter1-beta.git
   git push -u origin main
   ```

   The first push may open Git Credential Manager so you can sign in to GitHub. You do not need to install Python packages or run a build command.
3. Sign in to Render, choose **New → Web Service**, connect GitHub if prompted, and select `statistics-tutor-chapter1-beta`.
4. Set these service values:
   - Name: `statistics-tutor-chapter1-beta`
   - Language: `Python 3`
   - Branch: `main`
   - Build command: leave blank
   - Start command: `python server.py`
   - Instance type: `Free`
5. Before deploying, add environment variable `BETA_PASSWORD` with value `2188`. It must be entered in Render's Environment settings, never committed to GitHub.
6. Deploy the service. When Render says it is live, open its `*.onrender.com` URL in Chrome on a phone. It should ask for username `student` and password `2188`.
7. Send testers the link and credentials through WhatsApp. Future commits pushed to GitHub automatically redeploy the linked Render service.

## Free service note

Render's free web services sleep after 15 minutes without traffic and can take about one minute to wake when a tester opens the link. The free plan is suitable for a beta, but not a production service. The site does not save tester inputs or feedback; feedback goes directly to WhatsApp only if the tester sends it.

See [Render's first deploy guide](https://render.com/docs/your-first-deploy), [web service settings](https://render.com/docs/web-services), and [environment variables guide](https://render.com/docs/configure-environment-variables).
