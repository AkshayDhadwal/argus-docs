# Websites

See how your website performs for the people who use it: page views, load times, Core Web Vitals, JavaScript errors and the calls your pages make to your own API, each linked to its backend trace when that API runs an Argus application SDK.

It uses one script tag, sets no cookies, and never sends the query string or fragment of a page address.

## Add a website

1. Open **Websites** in the menu and choose **Add a website**. Enter the domain (for example `shop.example.com`) and a name.
2. **Verify the domain.** Argus only accepts data from pages on a domain you have proved you own. Use any one of these, then choose **Check now**:
    - **DNS**: a TXT record on `_argus.shop.example.com` (or on the domain itself) with the value shown on the page.
    - **File**: a text file at `https://shop.example.com/.well-known/argus-verification.txt` containing the token shown.
    - **Meta tag**: the `<meta name="argus-site-verification" …>` tag shown, in the `<head>` of the home page.
3. **Add the script** shown on the site's page to every page's `<head>` (your layout or template):

    ```html
    <script src="https://app.onebyphantom.com/rum/v1/argus.js" data-key="obs_pub_…" async></script>
    ```

    The key is public: it only works for pages on your verified domain.

In a React, Vue, Angular, Next.js or Svelte app, put the same tag in `index.html` or the root layout. Route changes are recorded as page views without any other code. An npm package is not published yet.

## Options

Set these as attributes on the script tag.

| Attribute | What it does |
|---|---|
| `data-environment` | `production` (default), `staging`, … Shown as the environment of the data. |
| `data-release` | Your build's version or commit. |
| `data-sample-rate` | Share of sessions to monitor, `0` to `1` (default `1`). |
| `data-propagate` | Other origins of your API, comma-separated, that should receive a `traceparent` header. They must allow it in CORS. Your own origin always does. |
| `data-debug` | `true` logs what the script does to the browser console. |

From code, `window.Argus.captureException(error)` reports a handled error, `Argus.setRoute('/products/:id')` names the current view's route pattern, and `Argus.flush()` sends queued events now.

## What you see

A website's page shows, for the last hour, day or week:

- **Page views, sessions and JavaScript errors.**
- **Core Web Vitals** at the 75th percentile (the way Google rates them), with the share of visits rated good, needs improvement and poor: LCP, INP, CLS, FCP and TTFB.
- **Pages** with their load time and LCP.
- **Errors**, grouped by message, with the stack.
- **API calls** your pages make: how often, p95 time, error rate, and a link to the trace when the call reached an instrumented backend.
- **Browsers, devices, operating systems and where visitors come from.**

The list shows each site's state: waiting for verification, no data yet, or receiving data.

## Privacy

- No cookies. A random id in the browser tab's `sessionStorage` groups one visit.
- Page addresses are kept without their query string or fragment. Only the referring site's host is kept, not its path.
- The visitor's IP address is used to limit abuse and is not stored. The browser, its version, the operating system and the device type are taken from the user agent.
- Credentials that appear in error messages (passwords, tokens, keys) are masked. Other personal data in a message is not detected: don't put it in error messages.
- You decide which sites send data. For your visitors' data you are the controller and Argus is your processor. See the [privacy policy](https://app.onebyphantom.com/privacy).

Data follows your workspace's retention (logs 15 days, traces 7 days) and counts against your daily limits, like application data.

## If nothing arrives

Open the browser console on your page. The script says once why events are refused:

| Message | Cause |
|---|---|
| `unknown site key` (401) | The key is wrong. Copy it from the site's page. |
| `… is not verified yet` (403) | Finish the domain verification. |
| `this page (…) is not on …` (403) | The page is on a different domain than the site. Add that domain as its own site. |
| `events from localhost are off` (403) | Choose **Accept data from localhost** on the site's page to test on your machine. |
| `too many events` (429) | A rate limit. It clears within a minute. |

Browsers and bots that identify themselves as crawlers are ignored on purpose.

## Not available yet

Session replay, identifying users, custom events from the page, source maps for stack traces, and alert rules on Web Vitals or error rate.
