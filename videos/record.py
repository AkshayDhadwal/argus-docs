"""Record the docs walkthrough videos against the local demo (videos/demo).

    .venv/bin/python videos/record.py [name ...]      # default: all
Output: docs/videos/<name>.mp4 + <name>.jpg (poster). 1280x720, H.264, no audio, captions burned in.

Each video is a scripted browser session: a caption bar explains each step, a visible cursor moves to
what is clicked. Re-run after UI changes; the scripts use visible text and ids, not coordinates.
"""
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = os.environ.get("DEMO_URL", "http://localhost:18080")
EMAIL, PASSWORD = "maya@onebyphantom.com", "demo-password-123"
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "videos"
WORK = Path(__file__).resolve().parent / ".work"
DEMO = Path(__file__).resolve().parent / "demo"
W, H = 1280, 720

# Caption bar + cursor, re-created on every page (the caption survives navigation via sessionStorage).
OVERLAY = """
(() => {
  const css = `#argus-cap{position:fixed;left:50%;bottom:22px;transform:translateX(-50%);z-index:2147483647;max-width:1100px;
    background:rgba(13,17,23,.92);color:#fff;font:600 19px/1.35 -apple-system,Segoe UI,Inter,Roboto,sans-serif;padding:12px 22px;
    border-radius:10px;box-shadow:0 6px 24px rgba(0,0,0,.35);text-align:center;transition:opacity .25s}
    #argus-cap:empty{opacity:0}
    #argus-cur{position:fixed;left:0;top:0;width:22px;height:22px;margin:-11px 0 0 -11px;border-radius:50%;z-index:2147483646;
    background:rgba(31,157,98,.35);border:2px solid #1f9d62;pointer-events:none;transition:transform .08s}
    #argus-cur.down{transform:scale(.7);background:rgba(31,157,98,.7)}`;
  const add = () => {
    if (document.getElementById('argus-cap') || !document.body) return;
    const s = document.createElement('style'); s.textContent = css; document.head.appendChild(s);
    const c = document.createElement('div'); c.id = 'argus-cap'; c.textContent = sessionStorage.getItem('argus-cap') || '';
    const k = document.createElement('div'); k.id = 'argus-cur';
    const p = JSON.parse(sessionStorage.getItem('argus-cur') || '[640,360]'); k.style.left = p[0] + 'px'; k.style.top = p[1] + 'px';
    document.body.append(c, k);
  };
  document.addEventListener('DOMContentLoaded', add); add();
  addEventListener('mousemove', e => { const k = document.getElementById('argus-cur'); if (k) { k.style.left = e.clientX + 'px'; k.style.top = e.clientY + 'px'; }
    sessionStorage.setItem('argus-cur', JSON.stringify([e.clientX, e.clientY])); }, true);
  addEventListener('mousedown', () => document.getElementById('argus-cur')?.classList.add('down'), true);
  addEventListener('mouseup', () => document.getElementById('argus-cur')?.classList.remove('down'), true);
  window.__argusCap = t => { sessionStorage.setItem('argus-cap', t); const c = document.getElementById('argus-cap'); if (c) c.textContent = t; };
})();
"""


class Shot:
    def __init__(self, page):
        self.p = page
        self.x, self.y = W / 2, H / 2

    def cap(self, text, hold=None):
        self.p.evaluate("t => window.__argusCap && window.__argusCap(t)", text)
        self.p.wait_for_timeout(int((hold if hold is not None else max(1.8, len(text) / 16)) * 1000))

    def move(self, loc):
        loc.scroll_into_view_if_needed()
        box = loc.bounding_box()
        tx, ty = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
        self.p.mouse.move(tx, ty, steps=22)
        self.x, self.y = tx, ty
        self.p.wait_for_timeout(250)

    def click(self, loc, after=700):
        self.move(loc)
        self.p.mouse.down(); self.p.wait_for_timeout(90); self.p.mouse.up()
        self.p.wait_for_timeout(after)

    def type(self, loc, text, delay=55):
        self.click(loc, after=150)
        loc.press_sequentially(text, delay=delay)
        self.p.wait_for_timeout(300)

    def go(self, path, wait=900):
        self.p.goto(BASE + path)
        self.p.wait_for_load_state("networkidle")
        self.p.wait_for_timeout(wait)

    def scroll_to(self, loc, offset=90):
        self.p.evaluate("([el, o]) => window.scrollTo({top: el.getBoundingClientRect().top + window.scrollY - o, behavior: 'smooth'})",
                        [loc.element_handle(), offset])
        self.p.wait_for_timeout(1100)


# ---------------------------------------------------------------- scenes

def sign_up(s):
    s.go("/signup")
    s.cap("Create an Argus account: it's free during the preview.")
    s.move(s.p.get_by_text("Sign up with Google"))
    s.cap("One click with Google…")
    s.cap("…or with your email and a password.", 1.6)
    s.type(s.p.locator("input[name=email]"), "priya@onebyphantom.com")
    s.type(s.p.locator("input[name=password]"), "a long enough passphrase", delay=35)
    s.cap("Use an address you read: incident alerts go there.")
    s.click(s.p.get_by_role("button", name="Create account"), after=1500)
    s.p.wait_for_load_state("networkidle")
    s.cap("Your workspace is ready. Next: connect your first server.", 2.6)


def add_linux_server(s):
    s.go("/servers/new")
    s.cap("Servers → Add a server. Three steps: choose, run one command, done.")
    s.type(s.p.locator("#group"), "", delay=0)
    s.p.locator("#group").fill("")
    s.type(s.p.locator("#group"), "web")
    s.cap("A label groups servers in the fleet view and in alert rules.")
    s.click(s.p.get_by_text("Linux · x86_64", exact=False).first)
    s.click(s.p.get_by_text("Single-use command", exact=False).first)
    s.click(s.p.get_by_role("button", name="Create install command"), after=1200)
    cmd = s.p.locator("#cmd")
    cmd.wait_for()
    s.scroll_to(cmd, 160)
    s.cap("Copy this command and run it on the server as root.", 2.4)
    s.click(s.p.locator("#copy"))
    s.cap("It downloads the agent, checks its signature and enrolls the server.", 2.6)
    token = re.search(r"obs_enr_[A-Za-z0-9_\-]+", cmd.inner_text()).group(0)
    env = dict(os.environ, OBS_ENROLL_TOKEN=token)
    subprocess.run(["docker", "compose", "--profile", "hosts", "up", "-d", "app-1"], cwd=DEMO, env=env,
                   check=True, capture_output=True)
    s.scroll_to(s.p.locator("#step3"), 120)
    s.cap("Argus waits for the server and ticks each check as it comes in.")
    s.p.locator("#open").wait_for(state="visible", timeout=120_000)
    s.scroll_to(s.p.locator("#step3"), 120)
    s.cap("Connected. Metrics, logs and changes are flowing.", 2.2)
    s.click(s.p.locator("#open"), after=2000)
    s.cap("This is the server's page. Everything it reports lives here.", 2.8)


def tour_dashboard(s):
    s.go("/")
    s.p.evaluate("document.querySelector('.checklist, #checklist')?.remove()")
    s.cap("The fleet ledger: every server's health over time, with every change pinned on it.")
    led = s.p.get_by_text("What changed and what broke", exact=False).first
    s.scroll_to(led, 80)
    s.cap("Green is healthy. Pins mark package installs, restarts, config edits and deploys.", 3)
    s.click(s.p.get_by_role("link", name="Servers").first, after=1200)
    s.cap("Servers: search and filter the whole fleet.")
    s.click(s.p.get_by_role("link", name="web-1").first, after=1500)
    s.cap("A server's page: health, charts, recent changes and logs side by side.", 2.6)
    s.scroll_to(s.p.get_by_text("Installed services", exact=False).first, 80)
    s.cap("Argus discovers what runs on the server and how to monitor it.", 2.6)
    s.click(s.p.get_by_role("link", name="Logs").first, after=1500)
    s.cap("Logs: every server's logs in one place, searchable.", 2.4)


def incidents(s):
    s.go("/incidents")
    s.cap("Incidents open when a rule fires: here, Redis stopped on db-1.")
    first = s.p.locator("a[href^='/incidents/']").first
    s.click(first, after=1500)
    s.cap("The incident shows what fired, on which server, and what changed just before.", 2.8)
    ack = s.p.get_by_role("button", name="Acknowledge")
    if ack.count():
        s.click(ack.first, after=1200)
        s.cap("Acknowledge it so the team knows someone is on it.")
    s.cap("When the service is back, Argus resolves the incident by itself and tells you.", 2.6)


def alert_rules(s):
    s.go("/rules")
    s.cap("Alert rules: sensible defaults are on from the start.")
    s.scroll_to(s.p.get_by_text("Create rule", exact=False).first, 200)
    s.cap("Pick how early rules speak up, or write your own rule.", 2.4)
    s.move(s.p.get_by_role("button", name="Create rule").first)
    s.cap("Thresholds, how long they must hold, severity and which servers: all per rule.", 2.8)


def monitoring_setup(s):
    s.go("/hosts")
    s.click(s.p.get_by_role("link", name="db-1").first, after=1500)
    s.scroll_to(s.p.get_by_text("Installed services", exact=False).first, 80)
    s.cap("The agent found PostgreSQL. Deeper metrics need a read-only monitoring user.", 2.8)
    how = s.p.get_by_text("How to enable metrics", exact=False).first
    if how.count():
        s.click(how, after=1200)
        s.cap("Argus shows the exact, safe steps for this server.", 2.4)
    s.scroll_to(s.p.get_by_text("Monitoring setup", exact=False).first, 80)
    s.cap("Monitoring setup: what the agent collects. Changes are applied only after an owner or admin approves.", 3.2)


def invite_teammate(s):
    s.go("/admin")
    form = s.p.locator("#invite")
    s.scroll_to(form, 260)
    s.cap("Admin → Users: invite teammates with a role.")
    s.type(form.locator("input[name=email]"), "sam@onebyphantom.com")
    form.locator("select[name=role]").select_option("responder")
    s.cap("Responders can acknowledge and resolve incidents; viewers can only look.", 2.6)
    s.click(form.get_by_role("button", name="Invite"), after=1500)
    s.cap("They get an email with a link to set their password, or to sign in with Google.", 2.8)


SCENES = {"sign-up": (sign_up, False), "add-linux-server": (add_linux_server, True), "tour-dashboard": (tour_dashboard, True),
          "incidents": (incidents, True), "alert-rules": (alert_rules, True), "monitoring-setup": (monitoring_setup, True),
          "invite-teammate": (invite_teammate, True)}


def login_state(browser):
    ctx = browser.new_context(viewport={"width": W, "height": H})
    p = ctx.new_page()
    p.goto(BASE + "/login")
    p.fill("input[name=email]", EMAIL)
    p.fill("input[name=password]", PASSWORD)
    p.click("button[type=submit]")
    p.wait_for_load_state("networkidle")
    state = ctx.storage_state()
    ctx.close()
    return state


def reset_app1(browser, state):
    """Make the add-a-server take repeatable: retire the app-1 a previous take enrolled (Stop monitoring, then
    Remove after the 2-minute grace, through the app's own endpoints) and give the container a fresh identity."""
    ctx = browser.new_context(storage_state=state)
    p = ctx.new_page()
    p.goto(BASE + "/hosts")
    hrefs = p.eval_on_selector_all("a[href^='/hosts/']", "els => els.filter(e => e.textContent.trim() === 'app-1').map(e => e.getAttribute('href'))")
    hdr = {"Origin": BASE}
    for h in dict.fromkeys(hrefs):
        ctx.request.post(BASE + h + "/stop", form={"confirm": "app-1"}, headers=hdr, max_redirects=0)
    subprocess.run(["docker", "compose", "--profile", "hosts", "rm", "-sf", "app-1"], cwd=DEMO, capture_output=True)
    subprocess.run(["docker", "volume", "rm", "-f", "argus-demo_app1-id"], capture_output=True)
    if hrefs:
        print("app-1: stopped old enrollment; waiting 2.5 min to remove it")
        time.sleep(150)
        for h in dict.fromkeys(hrefs):
            ctx.request.post(BASE + h + "/remove", form={"confirm": "app-1"}, headers=hdr, max_redirects=0)
    ctx.close()


def record(browser, name, state):
    fn, needs_login = SCENES[name]
    d = WORK / name
    shutil.rmtree(d, ignore_errors=True)
    ctx = browser.new_context(viewport={"width": W, "height": H}, record_video_dir=str(d), record_video_size={"width": W, "height": H},
                              storage_state=state if needs_login else None, color_scheme="light",
                              bypass_csp=True)  # the app's CSP blocks the injected caption/cursor styles (recording only)
    ctx.add_init_script(OVERLAY)
    page = ctx.new_page()
    t0 = time.time()
    try:
        fn(Shot(page))
        page.wait_for_timeout(600)
    finally:
        video = page.video.path()
        ctx.close()
    OUT.mkdir(parents=True, exist_ok=True)
    mp4, jpg = OUT / f"{name}.mp4", OUT / f"{name}.jpg"
    # Skip the blank first frames; H.264 for every browser; small files.
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "0.6", "-i", video, "-c:v", "libx264", "-preset", "slow", "-crf", "27",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", str(mp4)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "2.5", "-i", str(mp4), "-frames:v", "1", "-q:v", "4", str(jpg)], check=True)
    print(f"{name}: {time.time() - t0:.0f}s, {mp4.stat().st_size / 1e6:.1f} MB")


def main():
    names = sys.argv[1:] or list(SCENES)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        state = login_state(browser)
        if "add-linux-server" in names:  # last, after a reset, so other scenes never show a retired app-1
            names = [n for n in names if n != "add-linux-server"] + ["add-linux-server"]
        for n in names:
            if n == "add-linux-server":
                reset_app1(browser, state)
            record(browser, n, state)
        browser.close()


if __name__ == "__main__":
    main()
