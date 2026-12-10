# Sign up and sign in

Create an Argus account with your email or Google, confirm your address, and protect it with two-factor sign-in.

<figure class="argus-video"><video controls preload="none" poster="../../videos/sign-up.jpg" src="../../videos/sign-up.mp4"></video><figcaption>Creating an Argus account</figcaption></figure>

## Create an account

Go to [onebyphantom.com/signup](https://onebyphantom.com/signup). There is no card and no sales call.

=== "Email and password"

    1. Enter your **work email**. Incident alerts go to this address, so use one you read.
    2. Choose a **password** of at least 12 characters. A short sentence works well. It can't contain your email address, and it can't be one character repeated.
    3. Click **Create account**.

=== "Google"

    1. Click **Sign up with Google**.
    2. Pick your Google account and approve.

    Google has already confirmed your address, so there is no confirmation email to click.

Argus creates a **workspace** for you and signs you in. You land on the setup page of the product you signed up from: [Add a server](add-a-server.md), add a cluster, or add an application. If you signed up from the main site you land on Home, which offers all three.

The workspace name comes from your email address. For `priya@acme.com` it's "Acme". For a personal address such as `priya@gmail.com` it's "Priya's workspace". The owner can rename it later on the account page.

!!! note
    If there's already an account for your email, Argus says so. Sign in instead, or reset your password.

## Confirm your email address

After an email sign-up, Argus sends you a confirmation link. Until you click it:

- A bar at the top of every page reminds you: **Confirm your email so incident alerts can reach you.**
- Incident alert emails are not sent to you.

The link works for 72 hours. To get a new one, click **Resend the link** in that bar, or **Send a new link** on your [account page](../guides/account-and-workspace.md).

!!! tip
    Didn't get the email? Check your spam folder. If your mail server rejects Argus mail or a message is marked as spam, Argus pauses email to that address. The account page then says so and explains how to resume.

## Sign in

Go to [onebyphantom.com/login](https://onebyphantom.com/login).

- **Email and password:** enter both and click **Sign in**.
- **Google:** click **Continue with Google**.

After 5 failed attempts, sign-in pauses for one minute. A browser session lasts up to 12 hours.

### Google sign-in and existing accounts

You can use **Continue with Google** with an account you created by email, as long as the Google address is the same. Argus links the two.

!!! warning
    If you never confirmed the email address of that account, linking Google removes its password and signs out its other sessions. This protects you if someone else registered your address first. You can set a new password at any time with **Forgot your password?**

If Google sign-in fails, the sign-in page says why. Common cases:

| Message | What to do |
|---|---|
| There's no Argus account for that Google address. | Create an account first, or ask an admin of your workspace for an invite. |
| This email is linked to a different Google account. | Sign in with that Google account, or with your password. |
| That Google sign-in took too long or started in another browser. | Try again in the same browser. |

## Reset your password

1. On the sign-in page, click **Forgot your password?**
2. Enter your email and click **Send the link**.
3. Open the email and choose a new password. The link works once, for one hour.

Resetting signs out your other browser sessions. It also confirms your email address, since the link reached your inbox.

If two-factor sign-in is on, you still need a code from your app after a reset.

Signed up with Google and want a password too (for example for the Android app)? Set a password on your [account page](../guides/account-and-workspace.md) (within 15 minutes of signing in with Google).

## Turn on two-factor sign-in

Two-factor sign-in asks for a code from an authenticator app after your password. Someone who learns your password still can't get in. It applies in the browser and in the Android app.

1. Open your [account page](https://onebyphantom.com/account) (click your email address at the top right).
2. Under **Two-factor sign-in**, click **Set up**.
3. In your authenticator app (Google Authenticator, Microsoft Authenticator, 1Password, Authy and others), add an account and scan the QR code. Can't scan? Type the key shown instead.
4. Enter the 6-digit code from the app and click **Turn on**.
5. Save the **10 recovery codes** somewhere safe, such as a password manager. Each works once. They are shown only once.

### Signing in with two-factor

After your password (or Google), enter the code from your app. Codes change every 30 seconds and each works once.

Lost your phone? Enter a recovery code instead, for example `k7m2-9xq4`.

After 5 wrong codes you need to enter your password again. You have 5 minutes to enter the code.

### Manage two-factor

On the account page you can:

- See how many recovery codes are left.
- **Get new recovery codes**: needs a current code. The old codes stop working.
- **Turn two-factor sign-in off**: needs your password and a code (or a recovery code).

## Joining an existing workspace

If a teammate invited you, Argus emails you a one-time setup link. Open it and set a password. The link works for 24 hours. See [Team and roles](../guides/team-and-roles.md).

## Next step

[Add your first server](add-a-server.md).
